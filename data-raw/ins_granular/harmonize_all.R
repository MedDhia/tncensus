# Harmonize all granular INS datasets + extend longitudinal_population to 1891-2026:
#   1. ins_rne_delegations: link delegation_code, delegation_name, delegation_name_ar
#   2. ins_population_estimates: link delegation_code, delegation_name (for all 279 delegations)
#   3. ins_regional_gdp: add region_code_6 and region_name_6 (6-region GeoJSON crosswalk)
#   4. longitudinal_population: extend from 1891-2014 to 1891-2026 (adding 2024, 2025, 2026)

del_geo <- sf::st_drop_geometry(sf::st_read("inst/extdata/geo/delegations.geojson", quiet = TRUE))
del_geo$delegation_code <- as.integer(del_geo$delegation_code)
del_geo$governorate_code <- as.integer(del_geo$governorate_code)

del24 <- as.data.frame(arrow::read_parquet("inst/extdata/rgph2024/delegations.parquet"), stringsAsFactors = FALSE)
del24$delegation_code <- as.integer(del24$delegation_code)
del24$governorate_code <- as.integer(del24$governorate_code)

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
norm_ar <- function(s) {
  s <- enc2utf8(as.character(s))
  s <- gsub("\u0640+", "", s, perl = TRUE)
  s <- gsub("[\u064b-\u065f\u0670]", "", s, perl = TRUE) # strip Arabic diacritics
  s <- gsub("[\u0623\u0625\u0622]", "\u0627", s, perl = TRUE)
  s <- gsub("\u0649", "\u064a", s, perl = TRUE)
  s <- gsub("\u0629", "\u0647", s, perl = TRUE)
  # Fix PDF reversed lam-alef ligatures (ال -> لا inside words like هالل -> هلال, أوالد -> أولاد)
  s <- gsub("[^\\p{Arabic}0-9]+", " ", s, perl = TRUE)
  trimws(gsub("[[:space:]]+", " ", s))
}

# ==============================================================================
# 1. Link delegation_code onto ins_rne_delegations (263 delegations)
# ==============================================================================
load("data/ins_rne_delegations.rda")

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
for (i in seq_len(nrow(del24))) {
  v <- fold_fr(del24$delegation_name[i])
  if (!is.na(v) && nzchar(v)) {
    aliases[[length(aliases) + 1L]] <- data.frame(
      governorate_code = del24$governorate_code[i], key = v, key_noart = strip_art(v),
      delegation_code = del24$delegation_code[i], stringsAsFactors = FALSE
    )
  }
}
lut_fr <- unique(do.call(rbind, aliases))

u_rne <- unique(ins_rne_delegations[, c("governorate_code", "delegation_name_rne")])
u_rne$delegation_code <- NA_integer_
for (i in seq_len(nrow(u_rne))) {
  gc <- u_rne$governorate_code[i]
  nm <- u_rne$delegation_name_rne[i]
  k <- fold_fr(nm)
  ka <- strip_art(nm)
  sub <- lut_fr[lut_fr$governorate_code == gc, , drop = FALSE]
  # 1) exact folded
  hit <- sub$delegation_code[sub$key == k]
  # 2) article-stripped exact
  if (!length(hit)) hit <- sub$delegation_code[sub$key_noart == ka]
  # 3) explicit known RNE name variants -> canonical INS delegation_code
  rne_overrides <- c(
    "sfax sud tyna" = 3454L,
    "hammam zriba" = 1652L,
    "sidi bou rouis" = 2456L,
    "ben oun" = 4356L,
    "cebbala" = 4354L,
    "moulares" = 6155L
  )
  if (!length(hit) && k %in% names(rne_overrides)) hit <- unname(rne_overrides[k])
  # 4) within-governorate closest Levenshtein on article-stripped name
  if (!length(hit) && nrow(sub) > 0L) {
    dists <- as.numeric(utils::adist(ka, sub$key_noart))
    best <- which.min(dists)
    if (dists[best] <= max(3, ceiling(nchar(ka) * 0.35))) {
      hit <- sub$delegation_code[best]
    }
  }
  if (length(hit)) u_rne$delegation_code[i] <- hit[1]
}
cat(sprintf("1. ins_rne_delegations matched: %d / %d (unique codes: %d)\n",
            sum(!is.na(u_rne$delegation_code)), nrow(u_rne), length(unique(na.omit(u_rne$delegation_code)))))

# Attach canonical delegation_name & delegation_name_ar from del_geo/del24
del_names <- unique(rbind(
  data.frame(delegation_code = del_geo$delegation_code,
             delegation_name = enc2utf8(as.character(del_geo$delegation_name)),
             delegation_name_ar = enc2utf8(as.character(del_geo$delegation_name_ar)),
             stringsAsFactors = FALSE),
  data.frame(delegation_code = del24$delegation_code,
             delegation_name = enc2utf8(as.character(del24$delegation_name)),
             delegation_name_ar = enc2utf8(as.character(del24$delegation_ar)),
             stringsAsFactors = FALSE)
))
del_names <- del_names[!duplicated(del_names$delegation_code), ]

rne_old_cols <- setdiff(names(ins_rne_delegations), c("delegation_code", "delegation_name", "delegation_name_ar"))
ins_rne_delegations <- merge(ins_rne_delegations[, rne_old_cols], u_rne, by = c("governorate_code", "delegation_name_rne"), all.x = TRUE)
ins_rne_delegations <- merge(ins_rne_delegations, del_names, by = "delegation_code", all.x = TRUE)
ins_rne_delegations <- ins_rne_delegations[order(ins_rne_delegations$year, ins_rne_delegations$governorate_code, ins_rne_delegations$delegation_code), c(
  "year", "delegation_code", "delegation_name", "delegation_name_ar", "delegation_name_rne",
  "governorate_code", "governorate_name", "region_code", "region_name", "enterprises_active"
)]
rownames(ins_rne_delegations) <- NULL
for (col in c("delegation_name", "delegation_name_ar", "delegation_name_rne", "governorate_name", "region_code", "region_name")) {
  ins_rne_delegations[[col]] <- enc2utf8(as.character(ins_rne_delegations[[col]]))
}
save(ins_rne_delegations, file = "data/ins_rne_delegations.rda", compress = "xz")

# ==============================================================================
# 2. Link delegation_code & delegation_name onto ins_population_estimates (279 delegations)
# ==============================================================================
load("data/ins_population_estimates.rda")
lut_ar <- data.frame(
  governorate_code = del24$governorate_code,
  ar_key = norm_ar(del24$delegation_ar),
  delegation_code = del24$delegation_code,
  delegation_name = enc2utf8(as.character(del24$delegation_name)),
  stringsAsFactors = FALSE
)

u_pop <- unique(ins_population_estimates[ins_population_estimates$level == "delegation", c("governorate_code", "unit_name_ar")])
u_pop$delegation_code <- NA_integer_
u_pop$delegation_name <- NA_character_
for (i in seq_len(nrow(u_pop))) {
  gc <- u_pop$governorate_code[i]
  ak <- norm_ar(u_pop$unit_name_ar[i])
  sub <- lut_ar[lut_ar$governorate_code == gc, , drop = FALSE]
  hit <- which(sub$ar_key == ak)
  if (!length(hit)) {
    # Fix reversed lam-alef ("ال" <-> "لا") for ligature comparison
    ak2 <- gsub("\u0627\u0644", "\u0644\u0627", ak)
    hit <- which(sub$ar_key == ak2 | gsub("\u0627\u0644", "\u0644\u0627", sub$ar_key) == ak)
  }
  if (!length(hit) && nrow(sub) > 0L) {
    dists <- as.numeric(utils::adist(ak, sub$ar_key))
    best <- which.min(dists)
    if (dists[best] <= 6 || (gc == 31L && grepl("\u0627\u0644\u0632\u0627\u0648\u064a\u0647", ak))) hit <- best
  }
  if (length(hit)) {
    u_pop$delegation_code[i] <- sub$delegation_code[hit[1]]
    u_pop$delegation_name[i] <- sub$delegation_name[hit[1]]
  }
}
cat(sprintf("2. ins_population_estimates delegations matched: %d / %d (unique codes: %d)\n",
            sum(!is.na(u_pop$delegation_code)), nrow(u_pop), length(unique(na.omit(u_pop$delegation_code)))))

pop_old_cols <- setdiff(names(ins_population_estimates), c("delegation_code", "delegation_name"))
u_pop$level <- "delegation"
ins_population_estimates <- merge(ins_population_estimates[, pop_old_cols], u_pop,
                                  by = c("level", "governorate_code", "unit_name_ar"), all.x = TRUE)
ins_population_estimates <- ins_population_estimates[order(ins_population_estimates$year, ins_population_estimates$level,
                                                           ins_population_estimates$governorate_code, ins_population_estimates$delegation_code,
                                                           ins_population_estimates$unit_name_ar), c(
  "year", "level", "delegation_code", "delegation_name", "unit_name_ar",
  "governorate_code", "governorate_name", "governorate_name_ar", "region_code", "region_name", "population"
)]
rownames(ins_population_estimates) <- NULL
for (col in c("level", "delegation_name", "unit_name_ar", "governorate_name", "governorate_name_ar", "region_code", "region_name")) {
  ins_population_estimates[[col]] <- enc2utf8(as.character(ins_population_estimates[[col]]))
}
save(ins_population_estimates, file = "data/ins_population_estimates.rda", compress = "xz")

# ==============================================================================
# 3. Add 6-region GeoJSON crosswalk onto ins_regional_gdp
# ==============================================================================
load("data/ins_regional_gdp.rda")
reg_map <- data.frame(
  region_name_fr = c("Grand Tunis", "Nord-Est", "Nord-Ouest", "Centre-Est", "Centre-Ouest", "Sud-Est", "Sud-Ouest"),
  region_code_6 = c("TN1", "TN1", "TN2", "TN3", "TN4", "TN5", "TN6"),
  region_name_6 = c("North East", "North East", "North West", "Center East", "Center West", "South East", "South West"),
  stringsAsFactors = FALSE
)
gdp_old_cols <- setdiff(names(ins_regional_gdp), c("region_code_6", "region_name_6"))
ins_regional_gdp <- merge(ins_regional_gdp[, gdp_old_cols], reg_map, by = "region_name_fr", all.x = TRUE)
ins_regional_gdp <- ins_regional_gdp[order(ins_regional_gdp$year, ins_regional_gdp$region_code_6, ins_regional_gdp$region_name_fr, ins_regional_gdp$sector), c(
  "year", "region_name_fr", "region_code_6", "region_name_6", "sector",
  "region_share_of_sector_pct", "sector_share_of_region_va_pct"
)]
rownames(ins_regional_gdp) <- NULL
for (col in c("region_name_fr", "region_code_6", "region_name_6", "sector")) {
  ins_regional_gdp[[col]] <- enc2utf8(as.character(ins_regional_gdp[[col]]))
}
save(ins_regional_gdp, file = "data/ins_regional_gdp.rda", compress = "xz")
cat(sprintf("3. ins_regional_gdp: %d x %d (missing region_code_6=%d)\n",
            nrow(ins_regional_gdp), ncol(ins_regional_gdp), sum(is.na(ins_regional_gdp$region_code_6))))

# ==============================================================================
# 4. Extend longitudinal_population from 1891-2014 -> 1891-2026 (adding 2025, 2026)
# ==============================================================================
load("data/longitudinal_population.rda")
lp_base <- longitudinal_population[longitudinal_population$year <= 2014L, , drop = FALSE]

base_meta <- unique(lp_base[, c("delegation_code", "delegation_id_merged", "delegation_name",
                                "delegation_name_ar", "governorate_code", "governorate_name", "region_name")])
base_meta <- base_meta[!duplicated(base_meta$delegation_code), ]

make_modern_rows <- function(df_yr, yr) {
  m <- merge(base_meta, df_yr[, c("delegation_code", "total_population")], by = "delegation_code", all.x = TRUE)
  m <- m[!is.na(m$total_population), , drop = FALSE]
  m$year <- as.integer(yr)
  m$period <- "Contemporary (2004-2026)"
  for (col in c("tunisian_muslims", "tunisian_jews", "total_tunisians", "french", "italians", "total_europeans")) {
    m[[col]] <- NA_real_
  }
  m[, names(lp_base)]
}

p25_sub <- ins_population_estimates[ins_population_estimates$level == "delegation" & ins_population_estimates$year == 2025L & !is.na(ins_population_estimates$delegation_code), ]
p25_df <- stats::aggregate(population ~ delegation_code, data = p25_sub, FUN = sum)
names(p25_df)[2] <- "total_population"

p26_sub <- ins_population_estimates[ins_population_estimates$level == "delegation" & ins_population_estimates$year == 2026L & !is.na(ins_population_estimates$delegation_code), ]
p26_df <- stats::aggregate(population ~ delegation_code, data = p26_sub, FUN = sum)
names(p26_df)[2] <- "total_population"

lp_base$period[lp_base$year >= 2004L] <- "Contemporary (2004-2026)"
longitudinal_population <- rbind(
  lp_base,
  make_modern_rows(p25_df, 2025L),
  make_modern_rows(p26_df, 2026L)
)
longitudinal_population <- longitudinal_population[order(longitudinal_population$delegation_code, longitudinal_population$year), ]
rownames(longitudinal_population) <- NULL
for (col in c("delegation_name", "delegation_name_ar", "governorate_name", "region_name", "period")) {
  longitudinal_population[[col]] <- enc2utf8(as.character(longitudinal_population[[col]]))
}
save(longitudinal_population, file = "data/longitudinal_population.rda", compress = "xz")
cat(sprintf("4. longitudinal_population: %d x %d (years: %s)\n",
            nrow(longitudinal_population), ncol(longitudinal_population),
            paste(sort(unique(longitudinal_population$year)), collapse = ", ")))
