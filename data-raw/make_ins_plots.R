# Generate 3 publication-grade figures showcasing the new harmonized INS datasets:
#   1. man/figures/plot_poverty_vs_firms_delegations.png
#   2. man/figures/plot_delegation_enterprises_2005_2024.png
#   3. man/figures/plot_vital_transition_1994_2023.png

suppressPackageStartupMessages({
  library(ggplot2)
  library(sf)
  library(patchwork)
  library(scales)
})

dir.create("man/figures", showWarnings = FALSE, recursive = TRUE)

load("data/ins_poverty_delegations.rda")
load("data/ins_rne_delegations.rda")
load("data/ins_rne_governorates.rda")
load("data/ins_governorate_annual.rda")
load("data/ins_demographics_annual.rda")
load("data/ins_population_estimates.rda")

del_sf <- st_read("inst/extdata/geo/delegations.geojson", quiet = TRUE)
del_sf$delegation_code <- as.integer(del_sf$delegation_code)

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

theme_pub <- function(base_size = 11) {
  theme_minimal(base_size = base_size) +
    theme(
      plot.title = element_text(face = "bold", size = base_size + 2, color = "#14213D", margin = margin(b = 4)),
      plot.subtitle = element_text(size = base_size - 1, color = "#4A5568", margin = margin(b = 8)),
      plot.caption = element_text(size = base_size - 2.5, color = "#718096", hjust = 0, margin = margin(t = 8)),
      panel.grid.minor = element_blank(),
      panel.grid.major = element_line(color = "#E2E8F0", linewidth = 0.35),
      legend.title = element_text(face = "bold", size = base_size - 1.5),
      legend.text = element_text(size = base_size - 2),
      strip.text = element_text(face = "bold", color = "#14213D"),
      plot.background = element_rect(fill = "#FAFAFA", color = NA),
      panel.background = element_rect(fill = "#FAFAFA", color = NA)
    )
}

# ==============================================================================
# PLOT 1: Delegation Poverty Map (2020) vs Private Enterprise Density (2024)
# ==============================================================================
rne24 <- ins_rne_delegations[ins_rne_delegations$year == 2024L, c("delegation_code", "enterprises_active")]
rne24 <- aggregate(enterprises_active ~ delegation_code, data = rne24, FUN = sum)

pov_df <- merge(ins_poverty_delegations, rne24, by = "delegation_code", all.x = TRUE)
pov_df$firms_per_1000 <- pov_df$enterprises_active / pov_df$population_2014 * 1000

map_pov <- merge(del_sf, pov_df[, c("delegation_code", "poverty_rate", "firms_per_1000")], by = "delegation_code", all.x = TRUE)

p1_map <- ggplot(map_pov) +
  geom_sf(aes(fill = poverty_rate), color = "white", linewidth = 0.08) +
  geom_sf(data = gov_sf, fill = NA, color = "#1A202C", linewidth = 0.28) +
  scale_fill_viridis_c(
    option = "magma", direction = -1, name = "Poverty\nRate (%)",
    limits = c(0, 55), breaks = c(0, 10, 20, 30, 40, 50), na.value = "#E2E8F0"
  ) +
  labs(title = "A. Small-Area Poverty Rate (264 Delegations)", subtitle = "INS / World Bank Poverty Map (2020)") +
  theme_void(base_size = 11) +
  theme(
    plot.title = element_text(face = "bold", size = 12, color = "#14213D", margin = margin(b = 2)),
    plot.subtitle = element_text(size = 9.5, color = "#4A5568", margin = margin(b = 4)),
    legend.position = "right",
    legend.title = element_text(face = "bold", size = 9),
    plot.background = element_rect(fill = "#FAFAFA", color = NA)
  )

sc_df <- pov_df[!is.na(pov_df$firms_per_1000) & pov_df$firms_per_1000 > 0 & pov_df$firms_per_1000 < 350, ]
r_val <- cor(log10(sc_df$firms_per_1000), sc_df$poverty_rate, use = "complete.obs")

lbl_codes <- c(1153L, 1158L, 4258L, 4259L, 3451L, 3151L, 4159L, 2258L)
lbl_df <- sc_df[sc_df$delegation_code %in% lbl_codes, ]

p1_sc <- ggplot(sc_df, aes(x = firms_per_1000, y = poverty_rate)) +
  geom_point(aes(color = region_name, size = population_2014 / 1000), alpha = 0.78) +
  geom_smooth(method = "loess", se = TRUE, color = "#14213D", fill = "#CBD5E0", linewidth = 0.9) +
  geom_text(data = lbl_df, aes(label = delegation_name, hjust = ifelse(firms_per_1000 > 180, 1.05, 0.5)),
            size = 2.9, fontface = "bold", color = "#1A202C", vjust = -0.8, check_overlap = TRUE) +
  scale_x_log10(breaks = c(10, 25, 50, 100, 250), labels = comma) +
  scale_color_manual(values = reg_pal, name = "Region") +
  scale_size_continuous(range = c(1.5, 6.5), guide = "none") +
  annotate("text", x = 140, y = 47, label = sprintf("r = %.2f (log firms vs poverty)", r_val),
           size = 3.3, fontface = "italic", color = "#2D3748") +
  labs(
    title = "B. Enterprise Density vs. Local Poverty",
    subtitle = "Bubble size proportional to delegation population",
    x = "Active Private Firms per 1,000 Inhabitants (2024, log scale)",
    y = "Delegation Poverty Rate (%, 2020)"
  ) +
  theme_pub(11) +
  theme(legend.position = "bottom", legend.box = "horizontal") +
  guides(color = guide_legend(nrow = 2, override.aes = list(size = 3.5)))

fig1 <- (p1_map | p1_sc) +
  plot_layout(widths = c(1.0, 1.35)) +
  plot_annotation(
    title = "Spatial Inequality in Tunisia: Local Poverty and Private-Sector Density",
    subtitle = "Linking INS / World Bank Small-Area Poverty Estimates (2020) with the National Business Registry (RNE 2024) across 264 delegations",
    caption = "Source: tncensus R package (ins_poverty_delegations, ins_rne_delegations, load_geojson('delegations')).",
    theme = theme(
      plot.title = element_text(face = "bold", size = 14.5, color = "#14213D"),
      plot.subtitle = element_text(size = 10.5, color = "#4A5568"),
      plot.caption = element_text(size = 8.5, color = "#718096", hjust = 0),
      plot.background = element_rect(fill = "#FAFAFA", color = NA)
    )
  )
ggsave("man/figures/plot_poverty_vs_firms_delegations.png", fig1, width = 13, height = 6.8, dpi = 240, bg = "#FAFAFA")

# ==============================================================================
# PLOT 2: 20 Years of Private Enterprise Dynamics (2005-2024)
# ==============================================================================
rne05 <- ins_rne_delegations[ins_rne_delegations$year == 2005L, c("delegation_code", "enterprises_active")]
rne05 <- aggregate(enterprises_active ~ delegation_code, data = rne05, FUN = sum)
names(rne05)[2] <- "firms_2005"
names(rne24)[2] <- "firms_2024"
gr_df <- merge(rne05, rne24, by = "delegation_code")
gr_df$growth_pct <- pmin(250, (gr_df$firms_2024 - gr_df$firms_2005) / gr_df$firms_2005 * 100)

map_gr <- merge(del_sf, gr_df, by = "delegation_code", all.x = TRUE)

p2_map <- ggplot(map_gr) +
  geom_sf(aes(fill = growth_pct), color = "white", linewidth = 0.08) +
  geom_sf(data = gov_sf, fill = NA, color = "#1A202C", linewidth = 0.28) +
  scale_fill_viridis_c(
    option = "mako", direction = -1, name = "20-Year\nGrowth (%)",
    limits = c(0, 250), breaks = c(0, 50, 100, 150, 200, 250),
    labels = c("0%", "50%", "100%", "150%", "200%", "250%+"), na.value = "#E2E8F0"
  ) +
  labs(title = "A. 20-Year Firm Growth by Delegation (2005-2024)", subtitle = "263 harmonized delegations (RNE 2024)") +
  theme_void(base_size = 11) +
  theme(
    plot.title = element_text(face = "bold", size = 12, color = "#14213D", margin = margin(b = 2)),
    plot.subtitle = element_text(size = 9.5, color = "#4A5568", margin = margin(b = 4)),
    legend.position = "right",
    legend.title = element_text(face = "bold", size = 9),
    plot.background = element_rect(fill = "#FAFAFA", color = NA)
  )

reg_ts <- aggregate(cbind(enterprises_active, enterprises_entries, enterprises_exits, net_entries) ~ year + region_name,
                    data = ins_rne_governorates, FUN = sum)

p2_top <- ggplot(reg_ts, aes(x = year, y = enterprises_active / 1000, color = region_name)) +
  geom_vline(xintercept = c(2011, 2020), linetype = "dashed", color = "#A0AEC0", linewidth = 0.5) +
  geom_line(linewidth = 1.05) +
  geom_point(size = 1.6) +
  annotate("text", x = 2011.2, y = 345, label = "2011 Revolution", hjust = 0, size = 3, color = "#4A5568") +
  annotate("text", x = 2020.2, y = 345, label = "COVID-19", hjust = 0, size = 3, color = "#4A5568") +
  scale_color_manual(values = reg_pal, name = "Region") +
  scale_x_continuous(breaks = seq(2005, 2024, 3)) +
  scale_y_continuous(labels = comma) +
  labs(
    title = "B. Active Private Enterprises by Region (2005-2024)",
    subtitle = "National total grew from 468k (2005) to 837k (2024)",
    x = NULL, y = "Active Firms (thousands)"
  ) +
  theme_pub(10.5) +
  theme(legend.position = "bottom") +
  guides(color = guide_legend(nrow = 2))

nat_rne <- aggregate(cbind(enterprises_entries, enterprises_exits, net_entries) ~ year,
                     data = ins_rne_governorates, FUN = sum)
p2_bot <- ggplot(nat_rne, aes(x = year, y = net_entries / 1000, fill = net_entries >= 0)) +
  geom_col(width = 0.72, show.legend = FALSE) +
  geom_hline(yintercept = 0, color = "#1A202C", linewidth = 0.45) +
  scale_fill_manual(values = c("TRUE" = "#2A9D8F", "FALSE" = "#D62828")) +
  scale_x_continuous(breaks = seq(2005, 2024, 3)) +
  labs(
    title = "C. National Net Firm Creations (Entries minus Exits)",
    subtitle = "2011 slowdown (+4.6k), 2018 RNE registry cleanup (-35k), and 2022-2023 stall",
    x = NULL, y = "Net Entries (thousands)"
  ) +
  theme_pub(10.5)

fig2 <- (p2_map | (p2_top / p2_bot)) +
  plot_layout(widths = c(1.0, 1.35)) +
  plot_annotation(
    title = "Two Decades of Tunisian Private-Sector Dynamics (2005-2024)",
    subtitle = "Annual delegation-level enterprise stocks and national firm demography from the INS National Business Registry (RNE)",
    caption = "Source: tncensus R package (ins_rne_delegations, ins_rne_governorates, load_geojson('delegations')).",
    theme = theme(
      plot.title = element_text(face = "bold", size = 14.5, color = "#14213D"),
      plot.subtitle = element_text(size = 10.5, color = "#4A5568"),
      plot.caption = element_text(size = 8.5, color = "#718096", hjust = 0),
      plot.background = element_rect(fill = "#FAFAFA", color = NA)
    )
  )
ggsave("man/figures/plot_delegation_enterprises_2005_2024.png", fig2, width = 13.2, height = 7.2, dpi = 240, bg = "#FAFAFA")

# ==============================================================================
# PLOT 3: 30-Year Governorate Vital Transition & 2021 COVID Mortality Shock
# ==============================================================================
gov_vital <- ins_governorate_annual[ins_governorate_annual$year >= 1997L, ]
reg_vital <- aggregate(cbind(crude_birth_rate, crude_death_rate) ~ year + region_name,
                       data = gov_vital, FUN = mean, na.rm = TRUE)

p3_cbr <- ggplot() +
  geom_line(data = gov_vital, aes(x = year, y = crude_birth_rate, group = governorate_code),
            color = "#CBD5E0", linewidth = 0.45, alpha = 0.7) +
  geom_line(data = reg_vital, aes(x = year, y = crude_birth_rate, color = region_name), linewidth = 1.1) +
  geom_vline(xintercept = c(2011, 2014), linetype = "dashed", color = "#A0AEC0", linewidth = 0.45) +
  annotate("text", x = 2014.3, y = 25.5, label = "Post-2011\nbaby boom peak", hjust = 0, size = 3, color = "#4A5568") +
  scale_color_manual(values = reg_pal, name = "Region") +
  scale_x_continuous(breaks = seq(1998, 2023, 5)) +
  labs(
    title = "A. Crude Birth Rate Across 24 Governorates (1997-2023)",
    subtitle = "Faint lines = individual governorates; bold lines = regional means (drop from 20.8 to 11.4 per 1,000)",
    x = NULL, y = "Births per 1,000 inhabitants"
  ) +
  theme_pub(11) +
  theme(legend.position = "none")

p3_cdr <- ggplot() +
  geom_line(data = gov_vital, aes(x = year, y = crude_death_rate, group = governorate_code),
            color = "#CBD5E0", linewidth = 0.45, alpha = 0.7) +
  geom_line(data = reg_vital, aes(x = year, y = crude_death_rate, color = region_name), linewidth = 1.1) +
  geom_vline(xintercept = 2021, linetype = "dashed", color = "#D62828", linewidth = 0.55) +
  annotate("text", x = 2020.6, y = 10.7, label = "2021 COVID-19\nmortality shock", hjust = 1, size = 3.1, fontface = "bold", color = "#D62828") +
  scale_color_manual(values = reg_pal, name = "Region") +
  scale_x_continuous(breaks = seq(1998, 2023, 5)) +
  labs(
    title = "B. Crude Death Rate Across 24 Governorates (1997-2023)",
    subtitle = "National CDR jumped from 6.8 (2020) to 9.1 (2021) per 1,000 before rebounding to 6.6 (2023)",
    x = NULL, y = "Deaths per 1,000 inhabitants"
  ) +
  theme_pub(11) +
  theme(legend.position = "bottom") +
  guides(color = guide_legend(nrow = 1))

fig3 <- (p3_cbr / p3_cdr) +
  plot_annotation(
    title = "Tunisia's Demographic Transition and COVID-19 Shock Across 24 Governorates (1997-2023)",
    subtitle = "Harmonized from all 22 editions of the INS Annuaire Statistique de la Tunisie (2001-2023)",
    caption = "Source: tncensus R package (ins_governorate_annual).",
    theme = theme(
      plot.title = element_text(face = "bold", size = 14, color = "#14213D"),
      plot.subtitle = element_text(size = 10.5, color = "#4A5568"),
      plot.caption = element_text(size = 8.5, color = "#718096", hjust = 0),
      plot.background = element_rect(fill = "#FAFAFA", color = NA)
    )
  )
ggsave("man/figures/plot_vital_transition_1994_2023.png", fig3, width = 11.5, height = 8.2, dpi = 240, bg = "#FAFAFA")

cat("Generated all 3 plots in man/figures/\n")
