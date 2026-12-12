# Build data/ins_governorate_annual.rda from extracted INS Annuaire CSV
in_csv <- Sys.getenv(
  "INS_GOV_CSV",
  unset = "/Users/mohameddhiahammami/.gemini/antigravity/brain/ffb58098-7846-4484-9021-162a03dc9707/scratch/ins_gov_out/ins_gov_latest.csv"
)

gov_raw <- utils::read.csv(in_csv, stringsAsFactors = FALSE)

# Track latest source edition per (governorate_code, year)
ed_max <- stats::aggregate(edition ~ governorate_code + year, data = gov_raw, FUN = max)
names(ed_max)[3] <- "source_edition"

# Reshape to wide panel
wide <- stats::reshape(
  gov_raw[, c("governorate_code", "year", "metric", "value")],
  idvar = c("governorate_code", "year"),
  timevar = "metric",
  direction = "wide"
)
names(wide) <- sub("value.", "", names(wide), fixed = TRUE)

# Enrich with canonical governorate and region metadata from GeoJSON
geo <- sf::st_drop_geometry(
  sf::st_read("inst/extdata/geo/governorates.geojson", quiet = TRUE)
)
meta <- geo[, c("governorate_code", "governorate_name", "governorate_name_ar", "region_code", "region_name")]
meta$governorate_code <- as.integer(meta$governorate_code)

df <- merge(wide, ed_max, by = c("governorate_code", "year"), all.x = TRUE)
df <- merge(meta, df, by = "governorate_code", all.y = TRUE)

# Order columns and rows cleanly
col_order <- c(
  "year",
  "governorate_code",
  "governorate_name",
  "governorate_name_ar",
  "region_code",
  "region_name",
  "population_thousands",
  "births_thousands",
  "crude_birth_rate",
  "deaths_thousands",
  "crude_death_rate",
  "marriages",
  "source_edition"
)
df <- df[, col_order]
df <- df[order(df$year, df$governorate_code), ]
rownames(df) <- NULL

# Enforce types and UTF-8 encoding
df$year <- as.integer(df$year)
df$governorate_code <- as.integer(df$governorate_code)
df$marriages <- as.integer(round(df$marriages))
df$source_edition <- as.integer(df$source_edition)
for (col in c("governorate_name", "governorate_name_ar", "region_code", "region_name")) {
  df[[col]] <- enc2utf8(as.character(df[[col]]))
}

ins_governorate_annual <- as.data.frame(df, stringsAsFactors = FALSE)
save(ins_governorate_annual, file = "data/ins_governorate_annual.rda", compress = "xz")

cat(sprintf(
  "Saved data/ins_governorate_annual.rda: %d rows x %d cols, years %d-%d, %d governorates\n",
  nrow(ins_governorate_annual),
  ncol(ins_governorate_annual),
  min(ins_governorate_annual$year),
  max(ins_governorate_annual$year),
  length(unique(ins_governorate_annual$governorate_code))
))
