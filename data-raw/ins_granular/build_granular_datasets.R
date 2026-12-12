# Build 5 high-granularity INS datasets into data/*.rda:
#   1. data/ins_poverty_delegations.rda   (264 delegations, 2020 INS/World Bank Poverty Map)
#   2. data/ins_population_estimates.rda  (279 delegations + 350 communes, Jan 1 2025 & 2026)
#   3. data/ins_regional_gdp.rda          (7 regions x economic sectors, 2016 Regional GDP)
#   4. data/ins_rne_governorates.rda      (24 governorates x 2005-2024: active, entries, exits)
#   5. data/ins_rne_delegations.rda       (~279 delegations x 2005-2024: active private firms)

base <- Sys.getenv(
  "INS_GRANULAR_DIR",
  unset = "/Users/mohameddhiahammami/.gemini/antigravity/brain/ffb58098-7846-4484-9021-162a03dc9707/scratch/ins_granular"
)

# Reference GeoJSON metadata for governorates and delegations
gov_geo <- sf::st_drop_geometry(sf::st_read("inst/extdata/geo/governorates.geojson", quiet = TRUE))
gov_meta <- gov_geo[, c("governorate_code", "governorate_name", "governorate_name_ar", "region_code", "region_name")]
gov_meta$governorate_code <- as.integer(gov_meta$governorate_code)

del_geo <- sf::st_drop_geometry(sf::st_read("inst/extdata/geo/delegations.geojson", quiet = TRUE))
del_meta <- del_geo[, c("delegation_code", "delegation_name", "delegation_name_ar", "governorate_code")]
del_meta$delegation_code <- as.integer(del_meta$delegation_code)
del_meta$governorate_code <- as.integer(del_meta$governorate_code)

fold_txt <- function(x) {
  x <- tolower(iconv(as.character(x), from = "UTF-8", to = "ASCII//TRANSLIT"))
  x <- gsub("['`^~\"]", "", x)
  x <- gsub("[^a-z0-9]+", " ", x)
  trimws(gsub("\\s+", " ", x))
}

# ==============================================================================
# 1. ins_poverty_delegations (2020 INS / World Bank Poverty Map)
# ==============================================================================
pov <- utils::read.csv(file.path(base, "ins_poverty_delegations.csv"), stringsAsFactors = FALSE)
pov$delegation_code <- as.integer(pov$delegation_code)
pov$governorate_code <- as.integer(pov$governorate_code)
pov <- merge(pov, del_meta[, c("delegation_code", "delegation_name", "delegation_name_ar")],
             by = "delegation_code", all.x = TRUE)
pov <- merge(pov, gov_meta, by = "governorate_code", all.x = TRUE)
pov$delegation_name <- ifelse(is.na(pov$delegation_name), pov$delegation_name_pdf, pov$delegation_name)
pov$poverty_ci95_low <- pmax(0, round(pov$poverty_rate - 1.96 * pov$poverty_se * 100, 2))
pov$poverty_ci95_high <- round(pov$poverty_rate + 1.96 * pov$poverty_se * 100, 2)

ins_poverty_delegations <- pov[order(pov$delegation_code), c(
  "delegation_code", "delegation_name", "delegation_name_ar",
  "governorate_code", "governorate_name", "region_code", "region_name",
  "population_2014", "poverty_rate", "poverty_se", "poverty_ci95_low", "poverty_ci95_high"
)]
rownames(ins_poverty_delegations) <- NULL
ins_poverty_delegations$population_2014 <- as.integer(ins_poverty_delegations$population_2014)
for (col in c("delegation_name", "delegation_name_ar", "governorate_name", "region_code", "region_name")) {
  ins_poverty_delegations[[col]] <- enc2utf8(as.character(ins_poverty_delegations[[col]]))
}
save(ins_poverty_delegations, file = "data/ins_poverty_delegations.rda", compress = "xz")
cat(sprintf("1. ins_poverty_delegations: %d x %d (missing gov=%d)\n",
            nrow(ins_poverty_delegations), ncol(ins_poverty_delegations), sum(is.na(ins_poverty_delegations$governorate_name))))

# ==============================================================================
# 2. ins_population_estimates (Jan 1, 2025 & 2026: 279 delegations + 350 communes)
# ==============================================================================
pop <- utils::read.csv(file.path(base, "ins_population_estimates.csv"), stringsAsFactors = FALSE, encoding = "UTF-8")
norm_ar <- function(s) {
  s <- enc2utf8(as.character(s))
  s <- gsub("\u0640+", "", s, perl = TRUE)
  s <- gsub("\\s+", " ", trimws(s), perl = TRUE)
  s <- gsub("[\u0623\u0625\u0622]", "\u0627", s, perl = TRUE)
  s <- gsub("\u0649", "\u064a", s, perl = TRUE)
  s <- gsub("\u0629", "\u0647", s, perl = TRUE)
  s
}
gov_ar_lut <- gov_meta
gov_ar_lut$ar_key <- norm_ar(gov_ar_lut$governorate_name_ar)
pop$ar_key <- norm_ar(pop$governorate_name_ar_pdf)
pop <- merge(pop, gov_ar_lut[, c("ar_key", "governorate_code", "governorate_name", "governorate_name_ar", "region_code", "region_name")],
             by = "ar_key", all.x = TRUE)
ins_population_estimates <- pop[order(pop$year, pop$level, pop$governorate_code, pop$unit_name_ar), c(
  "year", "level", "governorate_code", "governorate_name", "governorate_name_ar",
  "region_code", "region_name", "unit_name_ar", "population"
)]
rownames(ins_population_estimates) <- NULL
ins_population_estimates$year <- as.integer(ins_population_estimates$year)
ins_population_estimates$governorate_code <- as.integer(ins_population_estimates$governorate_code)
ins_population_estimates$population <- as.integer(ins_population_estimates$population)
for (col in c("level", "governorate_name", "governorate_name_ar", "region_code", "region_name", "unit_name_ar")) {
  ins_population_estimates[[col]] <- enc2utf8(as.character(ins_population_estimates[[col]]))
}
save(ins_population_estimates, file = "data/ins_population_estimates.rda", compress = "xz")
cat(sprintf("2. ins_population_estimates: %d x %d (missing gov=%d)\n",
            nrow(ins_population_estimates), ncol(ins_population_estimates), sum(is.na(ins_population_estimates$governorate_code))))

# ==============================================================================
# 3. ins_regional_gdp (2016 Regional GDP by 7 regions x economic sectors)
# ==============================================================================
pib_path <- file.path(base, "pib_regional.xlsx")
read_pib_sheet <- function(sheet, val_name) {
  raw <- suppressMessages(readxl::read_excel(pib_path, sheet = sheet, col_names = FALSE))
  # Find all stacked year-block title rows containing a 4-digit year (e.g. 2015, 2016)
  c1 <- as.character(raw[[1]])
  title_rows <- which(grepl("20[0-2][0-9]", c1) & grepl("contribution|structure", tolower(c1)))
  rows <- list()
  for (ti in seq_along(title_rows)) {
    r_start <- title_rows[ti]
    r_end <- if (ti < length(title_rows)) title_rows[ti + 1L] - 1L else nrow(raw)
    yr_m <- regmatches(c1[r_start], regexpr("20[0-2][0-9]", c1[r_start]))
    yr <- as.integer(yr_m)
    hdr_r <- r_start + 1L
    hdr <- as.character(unlist(raw[hdr_r, ]))
    reg_cols <- which(!is.na(hdr) & tolower(trimws(hdr)) != "total" & nzchar(trimws(hdr)))
    dat <- raw[(hdr_r + 1L):r_end, , drop = FALSE]
    sectors <- trimws(as.character(dat[[1]]))
    keep <- !is.na(sectors) & nzchar(sectors) & !grepl("^source|^note", tolower(sectors))
    dat <- dat[keep, , drop = FALSE]
    sectors <- sectors[keep]
    for (ci in reg_cols) {
      reg <- trimws(hdr[ci])
      vals <- suppressWarnings(as.numeric(dat[[ci]]))
      rows[[length(rows) + 1L]] <- data.frame(
        year = yr,
        region_name_fr = reg,
        sector = sectors,
        val = vals,
        stringsAsFactors = FALSE
      )
    }
  }
  out <- do.call(rbind, rows)
  names(out)[4] <- val_name
  out[!is.na(out[[val_name]]), , drop = FALSE]
}
pib1 <- read_pib_sheet(1, "region_share_of_sector_pct")
pib2 <- read_pib_sheet(2, "sector_share_of_region_va_pct")
ins_regional_gdp <- merge(pib1, pib2, by = c("year", "region_name_fr", "sector"), all = TRUE)
ins_regional_gdp <- ins_regional_gdp[order(ins_regional_gdp$region_name_fr, ins_regional_gdp$sector), ]
rownames(ins_regional_gdp) <- NULL
for (col in c("region_name_fr", "sector")) {
  ins_regional_gdp[[col]] <- enc2utf8(as.character(ins_regional_gdp[[col]]))
}
save(ins_regional_gdp, file = "data/ins_regional_gdp.rda", compress = "xz")
cat(sprintf("3. ins_regional_gdp: %d x %d (%d regions x %d sectors)\n",
            nrow(ins_regional_gdp), ncol(ins_regional_gdp),
            length(unique(ins_regional_gdp$region_name_fr)),
            length(unique(ins_regional_gdp$sector))))

# ==============================================================================
# 4. ins_rne_governorates (24 governorates x 2005-2024: active, entries, exits)
# ==============================================================================
rne_base <- file.path(base, "rne_clean", "Fichiers Excel")
gov_lut <- gov_meta
gov_lut$key <- fold_txt(gov_lut$governorate_name)
# Add common INS spelling variants
gov_lut_extra <- unique(rbind(
  gov_lut[, c("key", "governorate_code")],
  data.frame(
    key = c("kef", "le kef", "mannouba", "manouba", "la manouba", "mednine", "medenine", "kebeli", "kebili", "beja", "gabes", "sidi bouzid"),
    governorate_code = c(23L, 23L, 14L, 14L, 14L, 52L, 52L, 63L, 63L, 21L, 51L, 43L),
    stringsAsFactors = FALSE
  )
))

read_rne_gouv <- function(rel_path, metric_col) {
  raw <- suppressMessages(readxl::read_excel(file.path(rne_base, rel_path), col_names = FALSE))
  hdr_row <- which(apply(raw, 1, function(r) sum(grepl("^20(0[5-9]|1[0-9]|2[0-4])$", trimws(as.character(r)))) >= 5))[1]
  yrs <- suppressWarnings(as.integer(trimws(as.character(unlist(raw[hdr_row, ])))))
  yr_cols <- which(!is.na(yrs) & yrs >= 2000 & yrs <= 2030)
  dat <- raw[(hdr_row + 1):nrow(raw), , drop = FALSE]
  govs <- trimws(as.character(dat[[2]]))
  keys <- fold_txt(govs)
  keep <- !is.na(govs) & nzchar(govs) & !grepl("total|ensemble|non decl|etrang", keys)
  dat <- dat[keep, , drop = FALSE]
  keys <- keys[keep]
  rows <- list()
  for (ci in yr_cols) {
    rows[[length(rows) + 1L]] <- data.frame(
      key = keys,
      year = yrs[ci],
      val = suppressWarnings(as.integer(round(as.numeric(dat[[ci]])))),
      stringsAsFactors = FALSE
    )
  }
  out <- do.call(rbind, rows)
  out <- merge(out, gov_lut_extra, by = "key", all.x = TRUE)
  out <- out[!is.na(out$governorate_code) & !is.na(out$val), c("governorate_code", "year", "val")]
  names(out)[3] <- metric_col
  out
}

r_act <- read_rne_gouv("Evolution des entreprises et salaries du secteur prive durant la periode de 2005 a 2024/Nombre des entreprises du secteur prive/04_Gouv X Annee.xlsx", "enterprises_active")
r_ent <- read_rne_gouv("Demographie des entreprises/Evolution des entrees/04_Gouv.xlsx", "enterprises_entries")
r_ext <- read_rne_gouv("Demographie des entreprises/Evolution des sorties/04_Gouv.xlsx", "enterprises_exits")

rne_g <- Reduce(function(a, b) merge(a, b, by = c("governorate_code", "year"), all = TRUE), list(r_act, r_ent, r_ext))
rne_g <- merge(gov_meta, rne_g, by = "governorate_code", all.y = TRUE)
rne_g$net_entries <- rne_g$enterprises_entries - rne_g$enterprises_exits
ins_rne_governorates <- rne_g[order(rne_g$year, rne_g$governorate_code), c(
  "year", "governorate_code", "governorate_name", "governorate_name_ar",
  "region_code", "region_name",
  "enterprises_active", "enterprises_entries", "enterprises_exits", "net_entries"
)]
rownames(ins_rne_governorates) <- NULL
for (col in c("governorate_name", "governorate_name_ar", "region_code", "region_name")) {
  ins_rne_governorates[[col]] <- enc2utf8(as.character(ins_rne_governorates[[col]]))
}
save(ins_rne_governorates, file = "data/ins_rne_governorates.rda", compress = "xz")
cat(sprintf("4. ins_rne_governorates: %d x %d (%d-%d, %d govs)\n",
            nrow(ins_rne_governorates), ncol(ins_rne_governorates),
            min(ins_rne_governorates$year), max(ins_rne_governorates$year),
            length(unique(ins_rne_governorates$governorate_code))))

# ==============================================================================
# 5. ins_rne_delegations (~279 delegations x 2005-2024: active private firms)
# ==============================================================================
raw_d <- suppressMessages(readxl::read_excel(file.path(
  rne_base,
  "Evolution des entreprises et salaries du secteur prive durant la periode de 2005 a 2024/Nombre des entreprises du secteur prive/05_Delegation X Annee.xlsx"
), col_names = FALSE))
hdr_row <- which(apply(raw_d, 1, function(r) sum(grepl("^20(0[5-9]|1[0-9]|2[0-4])$", trimws(as.character(r)))) >= 5))[1]
yrs <- suppressWarnings(as.integer(trimws(as.character(unlist(raw_d[hdr_row, ])))))
yr_cols <- which(!is.na(yrs) & yrs >= 2000 & yrs <= 2030)
dat_d <- raw_d[(hdr_row + 1):nrow(raw_d), , drop = FALSE]
# Forward-fill governorate column
g_col <- as.character(dat_d[[1]])
for (i in seq_along(g_col)) {
  if ((is.na(g_col[i]) || !nzchar(trimws(g_col[i]))) && i > 1L) g_col[i] <- g_col[i - 1L]
}
d_col <- trimws(as.character(dat_d[[2]]))
keep <- !is.na(d_col) & nzchar(d_col) & !grepl("total|ensemble|non decl|etrang", fold_txt(d_col)) &
  !grepl("total|ensemble|non decl|etrang", fold_txt(g_col))
dat_d <- dat_d[keep, , drop = FALSE]
g_col <- trimws(g_col[keep])
d_col <- d_col[keep]

rows_d <- list()
for (ci in yr_cols) {
  rows_d[[length(rows_d) + 1L]] <- data.frame(
    key = fold_txt(g_col),
    delegation_name_rne = d_col,
    year = yrs[ci],
    enterprises_active = suppressWarnings(as.integer(round(as.numeric(dat_d[[ci]])))),
    stringsAsFactors = FALSE
  )
}
rne_d <- do.call(rbind, rows_d)
rne_d <- merge(rne_d, gov_lut_extra, by = "key", all.x = TRUE)
rne_d <- merge(rne_d, gov_meta, by = "governorate_code", all.x = TRUE)
rne_d <- rne_d[!is.na(rne_d$governorate_code) & !is.na(rne_d$enterprises_active), ]
ins_rne_delegations <- rne_d[order(rne_d$year, rne_d$governorate_code, rne_d$delegation_name_rne), c(
  "year", "governorate_code", "governorate_name", "region_code", "region_name",
  "delegation_name_rne", "enterprises_active"
)]
rownames(ins_rne_delegations) <- NULL
for (col in c("governorate_name", "region_code", "region_name", "delegation_name_rne")) {
  ins_rne_delegations[[col]] <- enc2utf8(as.character(ins_rne_delegations[[col]]))
}
save(ins_rne_delegations, file = "data/ins_rne_delegations.rda", compress = "xz")
cat(sprintf("5. ins_rne_delegations: %d x %d (%d-%d, %d govs, %d del-gov pairs)\n",
            nrow(ins_rne_delegations), ncol(ins_rne_delegations),
            min(ins_rne_delegations$year), max(ins_rne_delegations$year),
            length(unique(ins_rne_delegations$governorate_code)),
            nrow(unique(ins_rne_delegations[, c("governorate_code", "delegation_name_rne")]))))
