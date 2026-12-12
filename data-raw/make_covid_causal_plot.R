# Publication-grade 4-panel causal analysis of cross-governorate COVID-19
# excess mortality in Tunisia (2017-2023):
#   Panel A: Choropleth of 2021 causal excess mortality (per 1,000) across 24 governorates
#   Panel B: TWFE Dynamic Event-Study (2017-2023, ref = 2019) with clustered 95% CIs
#   Panel C: Ranked caterpillar plot of all 24 governorates with 95% counterfactual PIs & P-scores
#   Panel D: Cross-governorate heterogeneity vs. pre-pandemic poverty rate (2020)

suppressPackageStartupMessages({
  library(ggplot2)
  library(sf)
  library(patchwork)
  library(scales)
})

load("data/ins_governorate_annual.rda")
load("data/ins_poverty_delegations.rda")
gov_sf <- st_read("inst/extdata/geo/governorates.geojson", quiet = TRUE)
gov_sf$governorate_code <- as.integer(gov_sf$governorate_code)

reg_pal <- c(
  "North East"  = "#1B4965",
  "Centre East" = "#2A9D8F",
  "North West"  = "#E76F51",
  "Centre West" = "#D62828",
  "South East"  = "#F4A261",
  "South West"  = "#6D597A"
)

theme_pub <- function(base_size = 10.5) {
  theme_minimal(base_size = base_size) +
    theme(
      plot.title = element_text(face = "bold", size = base_size + 1.5, color = "#14213D", margin = margin(b = 3)),
      plot.subtitle = element_text(size = base_size - 1.2, color = "#4A5568", margin = margin(b = 7)),
      panel.grid.minor = element_blank(),
      panel.grid.major = element_line(color = "#E2E8F0", linewidth = 0.35),
      legend.title = element_text(face = "bold", size = base_size - 1.5),
      legend.text = element_text(size = base_size - 2),
      plot.background = element_rect(fill = "#FAFAFA", color = NA),
      panel.background = element_rect(fill = "#FAFAFA", color = NA)
    )
}

# Restrict to consistent corrected-deaths series (2017-2023)
d <- ins_governorate_annual[ins_governorate_annual$year >= 2017L & ins_governorate_annual$year <= 2023L, ]

# ==============================================================================
# 1. Dynamic TWFE Event-Study with Governorate-Clustered SEs (ref = 2019)
# ==============================================================================
d$yr_f <- relevel(factor(d$year), ref = "2019")
m_es <- lm(crude_death_rate ~ yr_f + factor(governorate_code), data = d)

# Compute CR1 governorate-clustered variance-covariance matrix in base R (zero extra deps)
X <- model.matrix(m_es)
u <- residuals(m_es)
bread <- solve(crossprod(X))
clusters <- d$governorate_code
G <- length(unique(clusters))
N <- nrow(X)
K <- ncol(X)
meat <- matrix(0, K, K)
for (g in unique(clusters)) {
  idx <- which(clusters == g)
  Xg <- X[idx, , drop = FALSE]
  ug <- u[idx]
  s <- crossprod(Xg, ug)
  meat <- meat + tcrossprod(s)
}
# Small-sample CR1 adjustment: G/(G-1) * (N-1)/(N-K)
V_cr <- (G / (G - 1)) * ((N - 1) / (N - K)) * (bread %*% meat %*% bread)
se_cr <- sqrt(diag(V_cr))

yrs_all <- 2017L:2023L
es_df <- data.frame(year = yrs_all, est = 0, se = 0)
for (i in seq_along(yrs_all)) {
  yr <- yrs_all[i]
  if (yr == 2019L) next
  nm <- paste0("yr_f", yr)
  es_df$est[i] <- coef(m_es)[nm]
  es_df$se[i] <- se_cr[nm]
}
# t-critical with G-1 = 23 df
tcrit <- qt(0.975, df = G - 1)
es_df$lo <- es_df$est - tcrit * es_df$se
es_df$hi <- es_df$est + tcrit * es_df$se
es_df$phase <- ifelse(es_df$year <= 2019L, "Pre-COVID (2017-2019)",
               ifelse(es_df$year == 2021L, "Delta Wave Peak (2021)", "Pandemic / Recovery"))

cat("=== TWFE EVENT STUDY (Governorate-Clustered CR1 SEs, df=23) ===\n")
print(es_df, row.names = FALSE, digits = 3)

# ==============================================================================
# 2. Governorate-Specific Counterfactual Excess Mortality (Karlinsky & Kobak / WHO)
# ==============================================================================
# Baseline = 2017-2019 mean & prediction interval using pooled pre-pandemic residual SD
pre <- d[d$year %in% 2017:2019, ]
m_pre <- lm(crude_death_rate ~ factor(governorate_code) + factor(year), data = pre)
sigma_pre <- summary(m_pre)$sigma # within-gov pre-pandemic SD

base <- aggregate(cbind(crude_death_rate, deaths_thousands) ~ governorate_code + governorate_name + region_name,
                  data = pre, FUN = mean)
names(base)[4:5] <- c("cdr_base", "deaths_base")

d21 <- merge(d[d$year == 2021L, ], base, by = c("governorate_code", "governorate_name", "region_name"))
d21$excess_cdr <- d21$crude_death_rate - d21$cdr_base
# Prediction SE for single future year vs 3-year mean: sigma_pre * sqrt(1 + 1/3)
se_pred <- sigma_pre * sqrt(1 + 1/3)
d21$ci_lo <- d21$excess_cdr - 1.96 * se_pred
d21$ci_hi <- d21$excess_cdr + 1.96 * se_pred
d21$pscore_pct <- 100 * d21$excess_cdr / d21$cdr_base
# Robustness check: Poisson GLM with log(population) offset (WHO / eLife specification)
# Use CDR-implied unrounded deaths (crude_death_rate * population_thousands) to avoid
# 0.1k (100-death) rounding noise in published deaths_thousands for small governorates.
pre$deaths_implied <- round(pre$crude_death_rate * pre$population_thousands)
d21$deaths_implied <- round(d21$crude_death_rate * d21$population_thousands)
d21$excess_deaths  <- d21$excess_cdr * d21$population_thousands

m_pois <- glm(deaths_implied ~ factor(governorate_code) + offset(log(population_thousands * 1000)),
              data = pre, family = poisson())
d21$pois_expected <- predict(m_pois, newdata = d21, type = "response")
d21$pois_pscore   <- 100 * (d21$deaths_implied - d21$pois_expected) / d21$pois_expected
r_pois            <- cor(d21$pscore_pct, d21$pois_pscore)
tot_excess_deaths <- round(sum(d21$excess_deaths))
cat(sprintf("\nCorrelation between additive P-score and Poisson offset P-score: r = %.4f\n", r_pois))
cat(sprintf("Total 2021 excess deaths: %s | Mean excess CDR: +%.2f per 1,000 (+%.1f%%)\n",
            format(tot_excess_deaths, big.mark = ","), mean(d21$excess_cdr), mean(d21$pscore_pct)))

# Aggregate delegation poverty (2020) to governorate population-weighted mean
pov_gov <- do.call(rbind, lapply(split(ins_poverty_delegations, ins_poverty_delegations$governorate_code), function(x) {
  data.frame(
    governorate_code = x$governorate_code[1],
    poverty_rate_gov = sum(x$population_2014 * x$poverty_rate) / sum(x$population_2014)
  )
}))
d21 <- merge(d21, pov_gov, by = "governorate_code", all.x = TRUE)

# ==============================================================================
# PANEL A: Choropleth Map of 2021 Causal Excess Mortality (per 1,000)
# ==============================================================================
map_df <- merge(gov_sf, d21[, c("governorate_code", "excess_cdr", "pscore_pct")], by = "governorate_code", all.x = TRUE)
pA <- ggplot(map_df) +
  geom_sf(aes(fill = excess_cdr), color = "white", linewidth = 0.35) +
  scale_fill_viridis_c(
    option = "inferno", direction = -1, name = "Excess CDR\n(per 1,000)",
    limits = c(2.25, 3.05), breaks = c(2.3, 2.5, 2.7, 2.9)
  ) +
  labs(
    title = "A. 2021 Excess Mortality Map",
    subtitle = "Causal excess CDR (per 1,000), 2021 vs 2017-2019"
  ) +
  theme_void(base_size = 10.5) +
  theme(
    plot.title = element_text(face = "bold", size = 12, color = "#14213D", margin = margin(b = 2)),
    plot.subtitle = element_text(size = 9.3, color = "#4A5568", margin = margin(b = 4)),
    plot.margin = margin(4, 16, 4, 4),
    legend.position = "right",
    legend.title = element_text(face = "bold", size = 8.8),
    plot.background = element_rect(fill = "#FAFAFA", color = NA)
  )

# ==============================================================================
# PANEL B: Dynamic TWFE Event-Study (2017-2023, ref = 2019)
# ==============================================================================
es_df$lbl <- ifelse(es_df$year == 2019L, "Ref (0.00)", sprintf("%+.2f", es_df$est))
es_df$lbl_hjust <- ifelse(es_df$year == 2020L, 1.15, ifelse(es_df$year == 2022L, -0.15, 0.5))
es_df$lbl_vjust <- ifelse(es_df$year %in% c(2020L, 2022L), -0.95, -1.25)

pB <- ggplot(es_df, aes(x = year, y = est)) +
  geom_hline(yintercept = 0, linetype = "dashed", color = "#718096", linewidth = 0.5) +
  geom_vline(xintercept = 2019.5, linetype = "dotted", color = "#D62828", linewidth = 0.6) +
  geom_ribbon(aes(ymin = lo, ymax = hi), fill = "#1B4965", alpha = 0.14) +
  geom_line(color = "#1B4965", linewidth = 0.95) +
  geom_errorbar(aes(ymin = lo, ymax = hi), width = 0.16, color = "#1B4965", linewidth = 0.7) +
  geom_point(aes(color = phase), size = 3.2) +
  geom_text(aes(label = lbl, hjust = lbl_hjust, vjust = lbl_vjust),
            size = 3.0, fontface = "bold", color = "#14213D") +
  scale_color_manual(values = c("Pre-COVID (2017-2019)" = "#4A5568",
                                "Delta Wave Peak (2021)" = "#D62828",
                                "Pandemic / Recovery" = "#1B4965"), guide = "none") +
  scale_x_continuous(breaks = 2017:2023, expand = expansion(mult = c(0.06, 0.08))) +
  scale_y_continuous(limits = c(-0.5, 3.05)) +
  labs(
    title = "B. Dynamic TWFE Event-Study (Governorate Fixed Effects)",
    subtitle = "95% CIs clustered by governorate (CR1, G = 24); ref = 2019",
    x = NULL, y = "Causal Effect on CDR (per 1,000)"
  ) +
  theme_pub(10.5)

# ==============================================================================
# PANEL C: Ranked Caterpillar Plot of All 24 Governorates (2021)
# ==============================================================================
d21 <- d21[order(d21$excess_cdr), ]
d21$gov_f <- factor(d21$governorate_name, levels = d21$governorate_name)
nat_mean <- mean(d21$excess_cdr)

pC <- ggplot(d21, aes(x = excess_cdr, y = gov_f, color = region_name)) +
  geom_vline(xintercept = nat_mean, linetype = "dashed", color = "#4A5568", linewidth = 0.55) +
  geom_errorbar(aes(xmin = ci_lo, xmax = ci_hi), orientation = "y", width = 0.25, linewidth = 0.65, alpha = 0.85) +
  geom_point(size = 2.6) +
  geom_text(aes(x = 3.24, label = sprintf("+%.1f%%", pscore_pct)),
            hjust = 0, size = 2.65, color = "#2D3748", show.legend = FALSE) +
  annotate("text", x = 3.24, y = 24.8, label = "P-score", hjust = 0, size = 2.75, fontface = "bold", color = "#14213D") +
  annotate("text", x = nat_mean + 0.025, y = 1.8, label = sprintf("Mean: +%.2f", nat_mean),
           hjust = 0, size = 2.85, fontface = "italic", color = "#4A5568") +
  scale_color_manual(values = reg_pal, name = "Region") +
  scale_x_continuous(limits = c(2.08, 3.44), breaks = seq(2.2, 3.2, 0.2)) +
  coord_cartesian(ylim = c(0.6, 25.2), clip = "off") +
  labs(
    title = "C. Governorate-Level 2021 Causal Excess Mortality & P-Scores",
    subtitle = "Point estimates with 95% counterfactual prediction intervals; right column = WHO P-score (%)",
    x = "2021 Causal Excess CDR (deaths per 1,000 above 2017-2019 baseline)", y = NULL
  ) +
  theme_pub(10.0) +
  theme(legend.position = "bottom", axis.text.y = element_text(size = 8.4)) +
  guides(color = guide_legend(nrow = 2, override.aes = list(size = 3)))

# ==============================================================================
# PANEL D: Effect Heterogeneity vs. Governorate Poverty Rate
# ==============================================================================
ct <- cor.test(d21$poverty_rate_gov, d21$excess_cdr)
ct_no_tunis <- cor.test(d21$poverty_rate_gov[d21$governorate_code != 11L],
                        d21$excess_cdr[d21$governorate_code != 11L])
lbl_govs <- c("Jendouba", "Tunis", "Le Kef", "Béja", "Tataouine", "Kairouan", "Sousse", "Ariana", "Ben Arous", "Kassérine")
d21_lbl <- d21[d21$governorate_name %in% lbl_govs, ]
d21_lbl$dy <- ifelse(d21_lbl$governorate_name == "Tunis", 0.036,
              ifelse(d21_lbl$governorate_name %in% c("Ariana", "Kassérine"), -0.028, 0.026))

pD <- ggplot(d21, aes(x = poverty_rate_gov, y = excess_cdr)) +
  geom_smooth(data = d21[d21$governorate_code != 11L, ], method = "lm", se = TRUE,
              color = "#14213D", fill = "#CBD5E0", linewidth = 0.85) +
  geom_point(aes(color = region_name, size = excess_deaths), alpha = 0.85) +
  geom_text(data = d21_lbl, aes(y = excess_cdr + dy, label = governorate_name),
            size = 2.85, fontface = "bold", color = "#1A202C") +
  annotate("text", x = 35.5, y = 2.34, hjust = 1, size = 3.0, fontface = "italic", color = "#2D3748",
           label = sprintf("All 24 govs: r = %.2f (p = %.3f)\nExcl. Tunis: r = %.2f (p = %.4f)",
                           ct$estimate, ct$p.value, ct_no_tunis$estimate, ct_no_tunis$p.value)) +
  scale_color_manual(values = reg_pal, guide = "none") +
  scale_size_continuous(range = c(2.5, 7.5), name = "2021 Excess\nDeaths", breaks = c(500, 1500, 3000), labels = comma) +
  scale_x_continuous(limits = c(3.0, 36.5), breaks = seq(5, 35, 5)) +
  scale_y_continuous(limits = c(2.28, 3.03)) +
  labs(
    title = "D. Heterogeneity: Excess Mortality vs. Pre-Pandemic Poverty",
    subtitle = sprintf("Bubble size = total 2021 excess deaths (~%s nationwide); Tunis = aging urban outlier",
                       format(round(tot_excess_deaths, -2), big.mark = ",")),
    x = "Pre-Pandemic Governorate Poverty Rate (%, INS/World Bank 2020)",
    y = "2021 Causal Excess CDR (per 1,000)"
  ) +
  theme_pub(10.5) +
  theme(legend.position = "bottom")

top_row <- (pA | pB) + plot_layout(widths = c(0.85, 1.35))
bot_row <- (pC | pD) + plot_layout(widths = c(1.05, 1.0))
fig <- (top_row / bot_row) +
  plot_layout(heights = c(0.95, 1.18)) +
  plot_annotation(
    title = "Cross-Governorate Causal Effects of COVID-19 on Mortality in Tunisia (2017-2023)",
    subtitle = sprintf("TWFE event-study and counterfactual excess-mortality estimation (Karlinsky & Kobak / WHO framework; Poisson offset robustness r = %.3f)", r_pois),
    caption = "Source: tncensus R package (ins_governorate_annual, ins_poverty_delegations, load_geojson('governorates')). Corrected-deaths regime (2017-2023).",
    theme = theme(
      plot.title = element_text(face = "bold", size = 14.5, color = "#14213D"),
      plot.subtitle = element_text(size = 10.2, color = "#4A5568"),
      plot.caption = element_text(size = 8.5, color = "#718096", hjust = 0),
      plot.background = element_rect(fill = "#FAFAFA", color = NA)
    )
  )

ggsave("man/figures/plot_covid_causal_mortality_gov.png", fig, width = 14, height = 10.5, dpi = 240, bg = "#FAFAFA")
cat("\nSaved man/figures/plot_covid_causal_mortality_gov.png\n")
