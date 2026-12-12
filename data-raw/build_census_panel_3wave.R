# Build harmonized 3-wave (2004, 2014, 2024) delegation socioeconomic panel:
#   data/census_panel_2004_2024.rda
# Combines rgph2004 (2004) with census_panel (2014 & 2024) across 9 harmonized
# Education, Literacy, and Labor indicators, harmonized to the 264 base
# delegations via delegations.geojson.

load("data/rgph2004.rda")
load("data/census_panel.rda")
del_geo <- sf::st_drop_geometry(sf::st_read("inst/extdata/geo/delegations.geojson", quiet = TRUE))
del_geo$delegation_code <- as.integer(del_geo$delegation_code)
del_geo$governorate_code <- as.integer(del_geo$governorate_code)

fold_fr <- function(x) {
  x <- tolower(iconv(as.character(x), from = "UTF-8", to = "ASCII//TRANSLIT"))
  x <- gsub("['`^~\"]", "", x)
  x <- gsub("[^a-z0-9]+", " ", x)
  trimws(gsub("[[:space:]]+", " ", x))
}
strip_art <- function(x) {
  x <- fold_fr(x)
  x <- gsub("\\b(le|la|les|el|al|es|en|et|de|du|des|djerba)\\b", " ", x)
  trimws(gsub("[[:space:]]+", " ", x))
}

# 1. Extract 2004 delegation rows (264 delegations)
r04 <- rgph2004[rgph2004$level == "delegation", , drop = FALSE]
r04$delegation_code <- as.integer(r04$delegation_id)
r04$pct_no_education_2004 <- as.numeric(r04$pct_over_10_educ_na)
r04$pct_primary_ed_2004 <- as.numeric(r04$pct_over_10_educ_primary)
r04$pct_secondary_ed_2004 <- as.numeric(r04$pct_over_10_educ_secondary)
r04$pct_higher_ed_2004 <- as.numeric(r04$pct_over_10_educ_tertiary)
r04$pct_illiterate_10plus_2004 <- as.numeric(r04$pct_illiterate_over_10)
r04$pct_enrollment_6_14_2004 <- as.numeric(r04$pct_enrollment_6_14)
r04$unemployment_rate_2004 <- as.numeric(r04$pct_unemployment_2004)
r04$participation_rate_2004 <- as.numeric(r04$labour_force_participation_rate_2004)
r04$employment_rate_2004 <- round(r04$participation_rate_2004 * (1 - r04$unemployment_rate_2004 / 100), 2)

# 2. Match census_panel rows (2014 & 2024) to canonical 264 delegation_code
cp <- census_panel[!is.na(census_panel$delegation_fr_2014) & nzchar(trimws(census_panel$delegation_fr_2014)), , drop = FALSE]
gov_lut <- unique(del_geo[, c("governorate_code", "governorate_name")])
gov_lut$gkey <- fold_fr(gov_lut$governorate_name)
gov_lut <- unique(rbind(
  gov_lut[, c("gkey", "governorate_code")],
  data.frame(
    gkey = c("kef", "le kef", "el kef", "elkef", "mannouba", "manouba", "la manouba", "mednine", "medenine", "kebeli", "kebili", "beja", "gabes", "sidi bouzid"),
    governorate_code = c(23L, 23L, 23L, 23L, 14L, 14L, 14L, 52L, 52L, 63L, 63L, 21L, 51L, 43L),
    stringsAsFactors = FALSE
  )
))
cp$gkey <- fold_fr(cp$governorate)
cp <- merge(cp, gov_lut[!duplicated(gov_lut$gkey), ], by = "gkey", all.x = TRUE)

aliases <- list()
for (i in seq_len(nrow(del_geo))) {
  gc <- del_geo$governorate_code[i]
  dc <- del_geo$delegation_code[i]
  vals <- c(del_geo$delegation_name[i], del_geo$delegation_name_ref[i],
            del_geo$delegation_name_2014[i], del_geo$delegation_name_2024[i],
            del_geo$delegation_name_2004[i],
            unlist(strsplit(as.character(del_geo$delegation_name_alt[i]), "|", fixed = TRUE)))
  for (v in unique(fold_fr(vals))) {
    if (!is.na(v) && nzchar(v) && v != "na") {
      aliases[[length(aliases) + 1L]] <- data.frame(
        governorate_code = gc, key = v, key_noart = strip_art(v),
        delegation_code = dc, stringsAsFactors = FALSE
      )
    }
  }
}
lut_fr <- unique(do.call(rbind, aliases))

cp$delegation_code <- NA_integer_
for (i in seq_len(nrow(cp))) {
  gc <- cp$governorate_code[i]
  if (is.na(gc)) next
  k <- fold_fr(cp$delegation_fr_2014[i])
  ka <- strip_art(cp$delegation_fr_2014[i])
  sub <- lut_fr[lut_fr$governorate_code == gc, , drop = FALSE]
  hit <- sub$delegation_code[sub$key == k]
  if (!length(hit)) hit <- sub$delegation_code[sub$key_noart == ka]
  if (!length(hit) && gc == 33L && grepl("chebba", k)) hit <- 3358L
  if (!length(hit) && nrow(sub) > 0L) {
    dists <- as.numeric(utils::adist(ka, sub$key_noart))
    best <- which.min(dists)
    if (dists[best] <= max(3, ceiling(nchar(ka) * 0.35))) hit <- sub$delegation_code[best]
  }
  if (length(hit)) cp$delegation_code[i] <- hit[1]
}
cp <- cp[!is.na(cp$delegation_code) & !duplicated(cp$delegation_code), , drop = FALSE]
cat(sprintf("Matched census_panel rows to delegation_code: %d / 264\n", nrow(cp)))

# Note: in census_panel, employment_rate_2014 is the 2014 labor force participation rate
# (taux d'activite, ~45.2%) while participation_rate_2014 stores active pop count;
# harmonize 2014 participation_rate and employment_rate to match 2004 and 2024 definitions:
cp$participation_rate_2014_pct <- round(as.numeric(cp$employment_rate_2014), 2)
cp$employment_rate_2014_pct <- round(cp$participation_rate_2014_pct * (1 - as.numeric(cp$unemployment_rate_2014) / 100), 2)
cp$participation_rate_2014 <- cp$participation_rate_2014_pct
cp$employment_rate_2014 <- cp$employment_rate_2014_pct

# 3. Assemble 3-wave panel (2004, 2014, 2024) + 20-year changes
vars9 <- c(
  "pct_no_education", "pct_primary_ed", "pct_secondary_ed", "pct_higher_ed",
  "pct_illiterate_10plus", "pct_enrollment_6_14",
  "unemployment_rate", "participation_rate", "employment_rate"
)
meta <- del_geo[, c("delegation_code", "delegation_name", "delegation_name_ar",
                    "governorate_code", "governorate_name", "region_code", "region_name")]

c04_cols <- c("delegation_code", "pop_2004", paste0(vars9, "_2004"))
c14_24_cols <- c("delegation_code", paste0(vars9, "_2014"), paste0(vars9, "_2024"))

df <- merge(meta, r04[, c04_cols], by = "delegation_code", all.x = TRUE)
df <- merge(df, cp[, c14_24_cols], by = "delegation_code", all.x = TRUE)

for (v in vars9) {
  df[[paste0(v, "_change_04_14")]] <- round(df[[paste0(v, "_2014")]] - df[[paste0(v, "_2004")]], 2)
  df[[paste0(v, "_change_14_24")]] <- round(df[[paste0(v, "_2024")]] - df[[paste0(v, "_2014")]], 2)
  df[[paste0(v, "_change_04_24")]] <- round(df[[paste0(v, "_2024")]] - df[[paste0(v, "_2004")]], 2)
}

df <- df[order(df$delegation_code), ]
rownames(df) <- NULL
df$pop_2004 <- as.integer(df$pop_2004)
for (col in c("delegation_name", "delegation_name_ar", "governorate_name", "region_code", "region_name")) {
  df[[col]] <- enc2utf8(as.character(df[[col]]))
}

census_panel_2004_2024 <- as.data.frame(df, stringsAsFactors = FALSE)
save(census_panel_2004_2024, file = "data/census_panel_2004_2024.rda", compress = "xz")

cat(sprintf("Saved data/census_panel_2004_2024.rda: %d x %d\n", nrow(census_panel_2004_2024), ncol(census_panel_2004_2024)))
cat("\n=== 20-YEAR MEANS ACROSS 264 DELEGATIONS (2004 -> 2014 -> 2024) ===\n")
for (v in vars9) {
  m04 <- mean(census_panel_2004_2024[[paste0(v, "_2004")]], na.rm = TRUE)
  m14 <- mean(census_panel_2004_2024[[paste0(v, "_2014")]], na.rm = TRUE)
  m24 <- mean(census_panel_2004_2024[[paste0(v, "_2024")]], na.rm = TRUE)
  cat(sprintf("  %-22s: %5.1f%% (2004) -> %5.1f%% (2014) -> %5.1f%% (2024) | 20y change: %+5.1f pp\n",
              v, m04, m14, m24, m24 - m04))
}
