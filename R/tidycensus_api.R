#' Load Variable Metadata for Tunisian Censuses
#'
#' Searchable codebook helper modeled after \code{tidycensus::load_variables()}.
#' Returns a data frame of available variable names, human-readable labels,
#' and thematic concepts for a given census year or the harmonized panel.
#'
#' @param year Integer or character. Census year (\code{2024}, \code{2014},
#'   \code{2004}, or \code{1984}). Ignored when \code{dataset = "panel"}.
#' @param dataset Character. Which dataset to inspect: \code{"auto"} (default,
#'   selects based on \code{year}), \code{"panel"} (harmonized 2014-2024
#'   delegation panel), \code{"longitudinal"} (1891-2026 delegation population),
#'   \code{"rgph2024"}, \code{"rgph2014"}, \code{"rgph2004"}, \code{"rgph1984"},
#'   \code{"poverty"} (2020 delegation poverty map), \code{"rne"} (2005-2024
#'   National Business Registry), \code{"ins_annual"} (1994-2023 INS Yearbook
#'   demographics), \code{"pop_estimates"} (2025-2026 delegation/commune
#'   population), or \code{"regional_gdp"} (2013/2016 regional GDP).
#'
#' @return A \code{data.frame} with columns \code{name}, \code{label},
#'   \code{concept}, \code{year}, and \code{dataset}.
#'
#' @examples
#' # Browse 2024 variables
#' v24 <- load_variables(2024)
#' head(v24)
#'
#' # Search for water or internet variables in 2024
#' subset(v24, grepl("SONEDE|internet", name, ignore.case = TRUE))
#'
#' # Browse harmonized 2014-2024 panel variables
#' v_panel <- load_variables(dataset = "panel")
#' head(v_panel)
#'
#' @export
load_variables <- function(
    year = 2024,
    dataset = c("auto", "panel", "longitudinal", "rgph2024", "rgph2014", "rgph2004", "rgph1984",
                "poverty", "rne", "ins_annual", "pop_estimates", "regional_gdp")
) {
  dataset <- match.arg(dataset)
  colonial_years <- c("1891", "1896", "1901", "1906", "1911", "1921", "1926", "1931", "1936", "1956")
  if (dataset == "auto") {
    yr_chr <- as.character(year)[1L]
    if (yr_chr %in% colonial_years) {
      dataset <- "longitudinal"
    } else {
      dataset <- switch(
        yr_chr,
        "2024" = "rgph2024",
        "2014" = "rgph2014",
        "2004" = "rgph2004",
        "1984" = "rgph1984",
        "panel" = "panel",
        "longitudinal" = "longitudinal",
        stop("Unsupported year: ", year,
             ". Choose 1891-1956, 1984, 2004, 2014, 2024, or dataset = 'panel'/'longitudinal'.",
             call. = FALSE)
      )
    }
  }

  if (dataset == "longitudinal") {
    return(data.frame(
      name = c(
        "tunisian_muslims", "tunisian_jews", "total_tunisians",
        "french", "italians", "total_europeans", "total_population"
      ),
      label = c(
        "Tunisian Muslim population (1926-1956)",
        "Tunisian Jewish population (1926-1956)",
        "Total Tunisian population (1926-1956)",
        "French population (1891-1936)",
        "Italian population (1911-1936)",
        "Total European population (1911-1936)",
        "Total enumerated population (1891-2026)"
      ),
      concept = "Longitudinal Population (1891-2026)",
      year = "1891-2026",
      dataset = "longitudinal",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "poverty") {
    return(data.frame(
      name = c("population_2014", "poverty_rate", "poverty_se", "poverty_ci95_low", "poverty_ci95_high"),
      label = c(
        "2014 census population used in small-area estimation",
        "Estimated poverty headcount rate (%)",
        "Standard error of poverty rate (proportion)",
        "Lower 95% confidence bound (%)",
        "Upper 95% confidence bound (%)"
      ),
      concept = "Poverty Map (2020)",
      year = "2020",
      dataset = "poverty",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "rne") {
    return(data.frame(
      name = c("enterprises_active", "enterprises_entries", "enterprises_exits", "net_entries"),
      label = c(
        "Active private-sector enterprises (delegation & governorate)",
        "Annual enterprise entries / creations (governorate)",
        "Annual enterprise exits / closures (governorate)",
        "Net enterprise creations (governorate)"
      ),
      concept = "National Business Registry (RNE 2005-2024)",
      year = "2005-2024",
      dataset = "rne",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "ins_annual") {
    return(data.frame(
      name = c("population_thousands", "births_thousands", "crude_birth_rate",
               "deaths_thousands", "crude_death_rate", "marriages"),
      label = c(
        "July 1 mid-year population (thousands)",
        "Live births (thousands)",
        "Crude birth rate (per 1,000)",
        "Deaths (thousands)",
        "Crude death rate (per 1,000)",
        "Registered marriages"
      ),
      concept = "INS Statistical Yearbooks (1994-2023)",
      year = "1994-2023",
      dataset = "ins_annual",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "pop_estimates") {
    return(data.frame(
      name = "population",
      label = "Official INS Jan 1 estimated population (delegation & commune)",
      concept = "Population Estimates (2025-2026)",
      year = "2025-2026",
      dataset = "pop_estimates",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "regional_gdp") {
    return(data.frame(
      name = c("region_share_of_sector_pct", "sector_share_of_region_va_pct"),
      label = c(
        "Region share of national sector output (%)",
        "Sector share of regional value added (%)"
      ),
      concept = "Regional GDP (2013, 2016)",
      year = "2013, 2016",
      dataset = "regional_gdp",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "panel") {
    env <- new.env(parent = emptyenv())
    utils::data("codebook", package = "tncensus", envir = env)
    cb <- env$codebook
    return(data.frame(
      name = cb$variable,
      label = cb$label,
      concept = cb$domain,
      year = "2014-2024",
      dataset = "panel",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "rgph2024") {
    del <- load_delegations()
    geo_cols <- c(
      "governorate_code", "governorate_name", "governorate_ar", "region",
      "delegation_code", "delegation_name", "delegation_ar",
      "lat", "lon", "delegation_id_salb_un"
    )
    ind_cols <- setdiff(names(del), geo_cols)
    themes <- sub("\\..*$", "", ind_cols)
    cb24 <- rgph2024_codebook()
    idx <- match(themes, cb24$indicator)
    labels <- ifelse(
      is.na(idx),
      ind_cols,
      paste0(cb24$description[idx], " [", sub("^[^.]+\\.", "", ind_cols), "]")
    )
    concepts <- ifelse(is.na(idx), themes, cb24$domain[idx])
    return(data.frame(
      name = ind_cols,
      label = labels,
      concept = concepts,
      year = "2024",
      dataset = "rgph2024",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "rgph2014") {
    cb14 <- rgph_codebook()
    geo_cols <- c("governorate", "delegation_ar", "delegation_name")
    cb14 <- cb14[!(cb14$variable %in% geo_cols), , drop = FALSE]
    return(data.frame(
      name = cb14$variable,
      label = cb14$label,
      concept = cb14$domain,
      year = "2014",
      dataset = "rgph2014",
      stringsAsFactors = FALSE
    ))
  }

  if (dataset == "rgph2004") {
    env <- new.env(parent = emptyenv())
    utils::data("rgph2004", package = "tncensus", envir = env)
    df04 <- env$rgph2004
    geo_cols <- c("id", "delegation_id", "delegation_name", "delegation_name_ar", "governorate_id")
    ind_cols <- setdiff(names(df04), geo_cols)
    return(data.frame(
      name = ind_cols,
      label = gsub("_", " ", ind_cols),
      concept = "RGPH 2004",
      year = "2004",
      dataset = "rgph2004",
      stringsAsFactors = FALSE
    ))
  }

  # rgph1984
  data.frame(
    name = c("literacy_rate", "enrollment_rate", "no_schooling", "primary", "secondary", "higher"),
    label = c(
      "Literacy rate by age and sex",
      "School enrollment rate by age and sex",
      "Share with no schooling",
      "Share with primary education",
      "Share with secondary education",
      "Share with higher education"
    ),
    concept = "Education (1984)",
    year = "1984",
    dataset = "rgph1984",
    stringsAsFactors = FALSE
  )
}


#' Query Tunisian Census Data in Tidy or Wide Format
#'
#' Unified query interface modeled after \code{tidycensus::get_decennial()} and
#' \code{tidycensus::get_acs()}. Retrieves Tunisian census indicators at the
#' requested administrative geography, optionally filters by governorate or
#' region, reshapes to tidy (long) or wide format, and optionally attaches
#' \code{sf} polygon geometries.
#'
#' @param geography Character. Administrative level: \code{"delegation"}
#'   (default), \code{"governorate"}, \code{"region"}, \code{"national"}, or
#'   \code{"sector"} (requires prior \code{\link{download_sectors}()}). Plural
#'   forms (e.g., \code{"delegations"}) are also accepted.
#' @param variables Character vector of variable names to retrieve. Named
#'   vectors (e.g., \code{c(water = "utility_connections.total.SONEDE")}) rename
#'   variables in the output, just like \pkg{tidycensus}. Use
#'   \code{\link{load_variables}()} to discover variable names. If \code{NULL},
#'   returns all indicator variables for the selected dataset.
#' @param year Integer or integer vector. Supports \code{2024} (default),
#'   \code{2014}, \code{2004}, or \code{c(2014, 2024)} (queries the harmonized
#'   \code{census_panel} using base indicator names such as
#'   \code{"pct_higher_ed"} or \code{"unemployment_rate"}).
#' @param governorate Optional character vector. Filter results to specific
#'   governorate name(s) or code(s) (case-insensitive partial match).
#' @param region Optional character vector. Filter results to specific region
#'   name(s) (case-insensitive partial match).
#' @param output Character. \code{"tidy"} (default, long format with
#'   \code{GEOID}, \code{NAME}, \code{variable}, \code{value}, \code{year}) or
#'   \code{"wide"} (one column per variable).
#' @param geometry Logical. If \code{TRUE}, attaches polygon geometries via
#'   \code{\link{load_geojson}()} and returns an \code{sf} object. Requires the
#'   \pkg{sf} package. Defaults to \code{FALSE}.
#' @param keep_geo_vars Logical. If \code{TRUE} and \code{geometry = TRUE},
#'   retains all multilingual GeoJSON metadata columns. Defaults to \code{FALSE}.
#' @param dataset Character. Optional dataset selector: \code{"auto"} (default,
#'   routes by \code{year}), \code{"poverty"} (2020 delegation poverty map),
#'   \code{"rne"} (2005-2024 National Business Registry), \code{"ins_annual"}
#'   (1994-2023 INS Statistical Yearbook demographics), or
#'   \code{"pop_estimates"} (2025-2026 delegation population estimates).
#'
#' @return A \code{data.frame} (or \code{sf} spatial data frame if
#'   \code{geometry = TRUE}).
#'
#' @examples
#' # Tidy query for 2024 delegation utility access
#' df <- get_tn_census(
#'   geography = "delegation",
#'   variables = c(
#'     sonede = "utility_connections.total.SONEDE",
#'     gas = "utility_connections.total.natural_gas"
#'   ),
#'   year = 2024,
#'   governorate = "Tunis"
#' )
#' head(df)
#'
#' # Multi-year panel query (2014 & 2024) in wide format
#' panel_df <- get_tn_census(
#'   geography = "delegation",
#'   variables = c("pct_higher_ed", "unemployment_rate"),
#'   year = c(2014, 2024),
#'   output = "wide"
#' )
#' head(panel_df)
#'
#' @export
get_tn_census <- function(
    geography = c("delegation", "governorate", "region", "national", "sector"),
    variables = NULL,
    year = 2024,
    governorate = NULL,
    region = NULL,
    output = c("tidy", "wide"),
    geometry = FALSE,
    keep_geo_vars = FALSE,
    dataset = c("auto", "poverty", "rne", "ins_annual", "pop_estimates")
) {
  # Normalize plural aliases
  geography <- tolower(as.character(geography[1L]))
  geography <- sub("s$", "", geography)
  geography <- match.arg(geography, c("delegation", "governorate", "region", "national", "sector"))
  output <- match.arg(output)
  dataset <- match.arg(dataset)

  if (geometry && geography == "sector") {
    stop("GeoJSON geometries are not bundled for sector level.", call. = FALSE)
  }
  if (geometry && !requireNamespace("sf", quietly = TRUE)) {
    stop("Package 'sf' is required when geometry = TRUE. Install with install.packages('sf').",
         call. = FALSE)
  }

  if (dataset != "auto") {
    res <- .query_ins_dataset(
      dataset = dataset, geography = geography, variables = variables,
      year = year, governorate = governorate, region = region, output = output
    )
    if (geometry) {
      res <- .attach_geometry(res, geography = geography, keep_geo_vars = keep_geo_vars)
    }
    return(res)
  }

  colonial_years <- c(1891L, 1896L, 1901L, 1906L, 1911L, 1921L, 1926L, 1931L, 1936L, 1956L)
  long_years <- c(colonial_years, 2004L, 2014L, 2025L, 2026L)

  if (identical(year, "all") || identical(year, "longitudinal")) {
    return(.query_longitudinal(
      geography = geography, variables = variables, years = long_years,
      governorate = governorate, region = region,
      output = output, geometry = geometry, keep_geo_vars = keep_geo_vars
    ))
  }

  yr_int <- as.integer(year)
  if (any(yr_int %in% colonial_years)) {
    if (!all(yr_int %in% long_years)) {
      stop("Longitudinal queries with colonial years support: ",
           paste(long_years, collapse = ", "), ".", call. = FALSE)
    }
    return(.query_longitudinal(
      geography = geography, variables = variables, years = sort(unique(yr_int)),
      governorate = governorate, region = region,
      output = output, geometry = geometry, keep_geo_vars = keep_geo_vars
    ))
  }

  # Handle multi-year panel query (e.g. year = c(2014, 2024))
  if (length(yr_int) > 1L) {
    if (!all(yr_int %in% c(2014L, 2024L))) {
      stop("Multi-year queries support c(2014, 2024) via census_panel or any combination of ",
           paste(long_years, collapse = ", "), " via longitudinal_population.", call. = FALSE)
    }
    if (geography != "delegation") {
      stop("Harmonized 2014-2024 panel queries only support geography = 'delegation'.", call. = FALSE)
    }
    return(.query_panel(
      variables = variables, years = sort(unique(yr_int)),
      governorate = governorate, region = region,
      output = output, geometry = geometry, keep_geo_vars = keep_geo_vars
    ))
  }

  yr <- yr_int[1L]
  if (yr == 2024L) {
    res <- .query_2024(geography, variables, governorate, region, output)
  } else if (yr == 2014L) {
    res <- .query_2014(geography, variables, governorate, output)
  } else if (yr == 2004L) {
    res <- .query_2004(geography, variables, governorate, output)
  } else {
    stop("Unsupported year: ", year, ". Choose 1891-1956, 2004, 2014, 2024, or 'all'.", call. = FALSE)
  }

  if (geometry) {
    res <- .attach_geometry(res, geography = geography, keep_geo_vars = keep_geo_vars)
  }
  res
}


#' @noRd
.rename_and_select_vars <- function(df, id_cols, variables) {
  avail <- setdiff(names(df), id_cols)
  if (is.null(variables)) {
    selected <- avail
    var_labels <- avail
  } else {
    missing_vars <- setdiff(unname(variables), names(df))
    if (length(missing_vars) > 0L) {
      stop(
        "Variable(s) not found: ", paste(missing_vars, collapse = ", "),
        ". Use load_variables() to see valid names.",
        call. = FALSE
      )
    }
    selected <- unname(variables)
    nms <- names(variables)
    var_labels <- if (is.null(nms)) selected else ifelse(nzchar(nms), nms, selected)
  }
  out <- df[, c(id_cols, selected), drop = FALSE]
  names(out)[seq(length(id_cols) + 1L, ncol(out))] <- var_labels
  list(data = out, vars = var_labels)
}

#' @noRd
.to_tidy <- function(df, id_cols, var_cols, year_val) {
  if (length(var_cols) == 0L) return(df)
  long_list <- lapply(var_cols, function(v) {
    sub_df <- df[, id_cols, drop = FALSE]
    sub_df$variable <- v
    sub_df$value <- suppressWarnings(as.numeric(df[[v]]))
    sub_df$year <- year_val
    sub_df
  })
  res <- do.call(rbind, long_list)
  rownames(res) <- NULL
  res
}

#' @noRd
.normalize_region_pattern <- function(region) {
  # Map French/English region aliases so either works seamlessly
  aliases <- c(
    "Nord Est" = "North East", "North East" = "Nord Est",
    "Nord Ouest" = "North West", "North West" = "Nord Ouest",
    "Centre Est" = "Centre East", "Centre East" = "Centre Est",
    "Centre Ouest" = "Centre West", "Centre West" = "Centre Ouest",
    "Sud Est" = "South East", "South East" = "Sud Est",
    "Sud Ouest" = "South West", "South West" = "Sud Ouest"
  )
  expanded <- unique(c(region, aliases[region]))
  expanded <- expanded[!is.na(expanded)]
  paste(expanded, collapse = "|")
}

#' @noRd
.filter_geo <- function(df, governorate = NULL, region = NULL, gov_col = "governorate", reg_col = "region") {
  if (!is.null(governorate) && gov_col %in% names(df)) {
    pat <- paste(governorate, collapse = "|")
    keep <- grepl(pat, as.character(df[[gov_col]]), ignore.case = TRUE)
    if ("governorate_code" %in% names(df)) {
      keep <- keep | (as.character(df[["governorate_code"]]) %in% as.character(governorate))
    }
    df <- df[keep, , drop = FALSE]
  }
  if (!is.null(region) && reg_col %in% names(df)) {
    pat <- .normalize_region_pattern(region)
    keep <- grepl(pat, as.character(df[[reg_col]]), ignore.case = TRUE)
    df <- df[keep, , drop = FALSE]
  }
  df
}

#' @noRd
.query_2024 <- function(geography, variables, governorate, region, output) {
  if (geography == "delegation") {
    raw <- load_delegations()
    raw <- .filter_geo(raw, governorate, region, gov_col = "governorate_name", reg_col = "region")
    raw$GEOID <- as.character(raw$delegation_code)
    raw$NAME <- raw$delegation_name
    raw$NAME_AR <- raw$delegation_ar
    raw$governorate <- raw$governorate_name
    id_cols <- c("GEOID", "NAME", "NAME_AR", "governorate", "region")
  } else if (geography == "governorate") {
    raw <- load_governorates()
    raw <- .filter_geo(raw, governorate, region, gov_col = "governorate_name", reg_col = "region")
    raw$GEOID <- as.character(raw$governorate_code)
    raw$NAME <- raw$governorate_name
    raw$NAME_AR <- raw$governorate_ar
    id_cols <- c("GEOID", "NAME", "NAME_AR", "region")
  } else if (geography == "region") {
    gov <- load_governorates()
    gov <- .filter_geo(gov, governorate = NULL, region = region, reg_col = "region")
    num_cols <- setdiff(names(gov), c("governorate_code", "governorate_name", "governorate_ar", "region", "district_name", "department_code", "lat", "lon"))
    if (!is.null(variables)) num_cols <- intersect(num_cols, unname(variables))
    agg_list <- lapply(split(gov, gov$region), function(sub_g) {
      vals <- lapply(num_cols, function(col) mean(as.numeric(sub_g[[col]]), na.rm = TRUE))
      names(vals) <- num_cols
      row <- data.frame(GEOID = sub_g$region[1L], NAME = sub_g$region[1L], stringsAsFactors = FALSE)
      cbind(row, as.data.frame(vals, check.names = FALSE, stringsAsFactors = FALSE))
    })
    raw <- do.call(rbind, agg_list)
    rownames(raw) <- NULL
    id_cols <- c("GEOID", "NAME")
  } else if (geography == "national") {
    raw <- load_national()
    raw$GEOID <- "TN"
    raw$NAME <- "Tunisia"
    id_cols <- c("GEOID", "NAME")
  } else {
    raw <- load_sectors()
    raw <- .filter_geo(raw, governorate, region, gov_col = "governorate_name", reg_col = "region")
    raw$GEOID <- as.character(raw$sector_code)
    raw$NAME <- raw$sector_name
    raw$governorate <- raw$governorate_name
    id_cols <- intersect(c("GEOID", "NAME", "delegation_name", "governorate", "region"), names(raw))
  }

  geo_exclude <- unique(c(
    id_cols, "governorate_code", "governorate_name", "governorate_ar",
    "delegation_code", "delegation_name", "delegation_ar", "sector_code", "sector_name",
    "lat", "lon", "delegation_id_salb_un", "district_name", "department_code"
  ))
  sel <- .rename_and_select_vars(raw[, c(id_cols, setdiff(names(raw), geo_exclude)), drop = FALSE], id_cols, variables)
  if (output == "wide") {
    sel$data$year <- 2024L
    return(sel$data)
  }
  .to_tidy(sel$data, id_cols, sel$vars, 2024L)
}

#' @noRd
.query_2014 <- function(geography, variables, governorate, output) {
  if (geography != "delegation") {
    stop("RGPH 2014 master table is only available at geography = 'delegation'.", call. = FALSE)
  }
  env <- new.env(parent = emptyenv())
  utils::data("rgph_master", package = "tncensus", envir = env)
  raw <- env$rgph_master
  raw <- .filter_geo(raw, governorate = governorate, gov_col = "governorate")
  raw$GEOID <- raw$delegation_name
  raw$NAME <- raw$delegation_name
  raw$NAME_AR <- raw$delegation_ar
  id_cols <- c("GEOID", "NAME", "NAME_AR", "governorate")
  clean_df <- raw[, c(id_cols, setdiff(names(raw), c(id_cols, "delegation_ar", "delegation_name"))), drop = FALSE]
  sel <- .rename_and_select_vars(clean_df, id_cols, variables)
  if (output == "wide") {
    sel$data$year <- 2014L
    return(sel$data)
  }
  .to_tidy(sel$data, id_cols, sel$vars, 2014L)
}

#' @noRd
.query_2004 <- function(geography, variables, governorate, output) {
  env <- new.env(parent = emptyenv())
  utils::data("rgph2004", package = "tncensus", envir = env)
  raw <- env$rgph2004
  if (geography == "delegation") {
    raw <- raw[!is.na(raw$delegation_id), , drop = FALSE]
    raw$GEOID <- as.character(raw$delegation_id)
    raw$NAME <- gsub("_", " ", raw$delegation_name)
    raw$NAME_AR <- gsub("_", " ", raw$delegation_name_ar)
    id_cols <- c("GEOID", "NAME", "NAME_AR")
  } else if (geography == "governorate") {
    raw <- raw[grepl("^Total_", raw$delegation_name), , drop = FALSE]
    raw$GEOID <- gsub("^Total_", "", raw$delegation_name)
    raw$NAME <- raw$GEOID
    id_cols <- c("GEOID", "NAME")
  } else if (geography == "national") {
    raw <- raw[raw$delegation_name == "Total", , drop = FALSE]
    raw$GEOID <- "TN"
    raw$NAME <- "Tunisia"
    id_cols <- c("GEOID", "NAME")
  } else {
    stop("RGPH 2004 supports geography = 'delegation', 'governorate', or 'national'.", call. = FALSE)
  }
  if (!is.null(governorate) && geography == "delegation") {
    pat <- paste(governorate, collapse = "|")
    raw <- raw[grepl(pat, as.character(raw$governorate_id), ignore.case = TRUE) |
                 grepl(pat, raw$NAME, ignore.case = TRUE), , drop = FALSE]
  }
  geo_exclude <- c("id", "delegation_id", "delegation_name", "delegation_name_ar", "governorate_id")
  clean_df <- raw[, c(id_cols, setdiff(names(raw), c(id_cols, geo_exclude))), drop = FALSE]
  sel <- .rename_and_select_vars(clean_df, id_cols, variables)
  if (output == "wide") {
    sel$data$year <- 2004L
    return(sel$data)
  }
  .to_tidy(sel$data, id_cols, sel$vars, 2004L)
}

#' @noRd
.query_panel <- function(variables, years, governorate, region, output, geometry, keep_geo_vars) {
  env <- new.env(parent = emptyenv())
  utils::data("census_panel", package = "tncensus", envir = env)
  raw <- env$census_panel
  raw <- .filter_geo(raw, governorate = governorate, region = region, gov_col = "gov_2024", reg_col = "region_2024")
  raw$GEOID <- ifelse(is.na(raw$delegation_fr_2024), raw$delegation_fr_2014, raw$delegation_fr_2024)
  raw$NAME <- raw$GEOID
  raw$NAME_AR <- raw$delegation_ar
  raw$governorate <- raw$gov_2024
  raw$region <- raw$region_2024
  id_cols <- c("GEOID", "NAME", "NAME_AR", "governorate", "region")

  if (is.null(variables)) {
    base_vars <- unique(sub("_(2014|2024|change)$", "", grep("_2024$", names(raw), value = TRUE)))
    base_vars <- setdiff(base_vars, c("delegation_fr", "gov", "region"))
    var_labels <- base_vars
  } else {
    base_vars <- unname(variables)
    nms <- names(variables)
    var_labels <- if (is.null(nms)) base_vars else ifelse(nzchar(nms), nms, base_vars)
  }

  year_frames <- lapply(years, function(yr) {
    cols_yr <- paste0(base_vars, "_", yr)
    missing_cols <- setdiff(cols_yr, names(raw))
    if (length(missing_cols) > 0L) {
      stop("Panel variable(s) not found: ", paste(missing_cols, collapse = ", "), call. = FALSE)
    }
    sub_df <- raw[, c(id_cols, cols_yr), drop = FALSE]
    names(sub_df)[seq(length(id_cols) + 1L, ncol(sub_df))] <- var_labels
    if (output == "wide") {
      sub_df$year <- as.integer(yr)
      return(sub_df)
    }
    .to_tidy(sub_df, id_cols, var_labels, as.integer(yr))
  })
  res <- do.call(rbind, year_frames)
  rownames(res) <- NULL

  if (geometry) {
    res <- .attach_geometry(res, geography = "delegation", keep_geo_vars = keep_geo_vars)
  }
  res
}

#' @noRd
.query_longitudinal <- function(geography, variables, years, governorate, region, output, geometry, keep_geo_vars) {
  if (geography == "sector") {
    stop("Longitudinal colonial-to-modern series is not available at sector level.", call. = FALSE)
  }
  env <- new.env(parent = emptyenv())
  utils::data("longitudinal_population", package = "tncensus", envir = env)
  raw <- env$longitudinal_population
  raw <- raw[raw$year %in% as.integer(years), , drop = FALSE]
  raw <- .filter_geo(raw, governorate = governorate, region = region, gov_col = "governorate_name", reg_col = "region_name")

  pop_cols <- c(
    "tunisian_muslims", "tunisian_jews", "total_tunisians",
    "french", "italians", "total_europeans", "total_population"
  )
  if (is.null(variables)) {
    variables <- "total_population"
  }

  if (geography == "delegation") {
    raw$GEOID <- as.character(raw$delegation_code)
    raw$NAME <- raw$delegation_name
    raw$NAME_AR <- raw$delegation_name_ar
    raw$governorate <- raw$governorate_name
    raw$region <- raw$region_name
    id_cols <- c("GEOID", "NAME", "NAME_AR", "governorate", "region")
  } else if (geography == "governorate") {
    grp <- paste(raw$governorate_code, raw$year, sep = "::")
    agg <- lapply(split(raw, grp), function(sub_df) {
      vals <- lapply(pop_cols, function(col) {
        if (all(is.na(sub_df[[col]]))) NA_real_ else sum(sub_df[[col]], na.rm = TRUE)
      })
      names(vals) <- pop_cols
      row <- data.frame(
        GEOID = as.character(sub_df$governorate_code[1L]),
        NAME = sub_df$governorate_name[1L],
        region = sub_df$region_name[1L],
        year = sub_df$year[1L],
        stringsAsFactors = FALSE
      )
      cbind(row, as.data.frame(vals, stringsAsFactors = FALSE))
    })
    raw <- do.call(rbind, agg)
    rownames(raw) <- NULL
    id_cols <- c("GEOID", "NAME", "region")
  } else if (geography == "region") {
    grp <- paste(raw$region_name, raw$year, sep = "::")
    agg <- lapply(split(raw, grp), function(sub_df) {
      vals <- lapply(pop_cols, function(col) {
        if (all(is.na(sub_df[[col]]))) NA_real_ else sum(sub_df[[col]], na.rm = TRUE)
      })
      names(vals) <- pop_cols
      row <- data.frame(
        GEOID = sub_df$region_name[1L],
        NAME = sub_df$region_name[1L],
        year = sub_df$year[1L],
        stringsAsFactors = FALSE
      )
      cbind(row, as.data.frame(vals, stringsAsFactors = FALSE))
    })
    raw <- do.call(rbind, agg)
    rownames(raw) <- NULL
    id_cols <- c("GEOID", "NAME")
  } else {
    agg <- lapply(split(raw, raw$year), function(sub_df) {
      vals <- lapply(pop_cols, function(col) {
        if (all(is.na(sub_df[[col]]))) NA_real_ else sum(sub_df[[col]], na.rm = TRUE)
      })
      names(vals) <- pop_cols
      row <- data.frame(
        GEOID = "TN",
        NAME = "Tunisia",
        year = sub_df$year[1L],
        stringsAsFactors = FALSE
      )
      cbind(row, as.data.frame(vals, stringsAsFactors = FALSE))
    })
    raw <- do.call(rbind, agg)
    rownames(raw) <- NULL
    id_cols <- c("GEOID", "NAME")
  }

  # Process year-by-year to preserve year column in tidy/wide output
  yr_frames <- lapply(sort(unique(raw$year)), function(yr) {
    sub_y <- raw[raw$year == yr, , drop = FALSE]
    sel <- .rename_and_select_vars(sub_y[, c(id_cols, pop_cols), drop = FALSE], id_cols, variables)
    if (output == "wide") {
      sel$data$year <- as.integer(yr)
      return(sel$data)
    }
    .to_tidy(sel$data, id_cols, sel$vars, as.integer(yr))
  })
  res <- do.call(rbind, yr_frames)
  rownames(res) <- NULL

  if (geometry) {
    res <- .attach_geometry(res, geography = geography, keep_geo_vars = keep_geo_vars)
  }
  res
}

#' @noRd
.attach_geometry <- function(df, geography, keep_geo_vars = FALSE) {
  level <- switch(
    geography,
    delegation = "delegations",
    governorate = "governorates",
    region = "regions",
    national = "national"
  )
  geo <- load_geojson(level)

  if (geography == "delegation") {
    # Match by delegation_code when numeric, otherwise by 2024/2014 French name
    if (all(grepl("^[0-9]+$", df$GEOID))) {
      geo_key <- "delegation_code"
      geo$delegation_code <- as.character(geo$delegation_code)
    } else {
      geo_key <- "delegation_name_2024"
    }
    if (!keep_geo_vars) {
      geo <- geo[, c(geo_key, "geometry")]
    }
    merged <- merge(geo, df, by.x = geo_key, by.y = "GEOID", all.y = TRUE)
    names(merged)[names(merged) == geo_key] <- "GEOID"
    return(merged)
  }

  if (geography == "governorate") {
    geo_key <- if (all(grepl("^[0-9]+$", df$GEOID))) "governorate_code" else "governorate_name"
    geo[[geo_key]] <- as.character(geo[[geo_key]])
    if (!keep_geo_vars) geo <- geo[, c(geo_key, "geometry")]
    merged <- merge(geo, df, by.x = geo_key, by.y = "GEOID", all.y = TRUE)
    names(merged)[names(merged) == geo_key] <- "GEOID"
    return(merged)
  }

  if (geography == "region") {
    if (!keep_geo_vars) geo <- geo[, c("region_name", "geometry")]
    merged <- merge(geo, df, by.x = "region_name", by.y = "GEOID", all.y = TRUE)
    names(merged)[names(merged) == "region_name"] <- "GEOID"
    return(merged)
  }

  # national
  if (!keep_geo_vars) geo <- geo[, c("iso3", "geometry")]
  cbind(geo[rep(1L, nrow(df)), , drop = FALSE], df)
}


# ==============================================================================
# tigris-style Administrative Boundary Helpers
# ==============================================================================

#' Load Tunisia National Boundary (tigris-style helper)
#'
#' Convenience wrapper around \code{\link{load_geojson}("national")} modeled
#' after \pkg{tigris} boundary functions.
#'
#' @return An \code{sf} spatial data frame with 1 polygon feature.
#' @export
#' @examples
#' if (requireNamespace("sf", quietly = TRUE)) {
#'   tn <- tn_national()
#' }
tn_national <- function() {
  load_geojson("national")
}

#' Load Tunisia Economic Regions Boundaries (tigris-style helper)
#'
#' Convenience wrapper around \code{\link{load_geojson}("regions")} modeled
#' after \pkg{tigris} boundary functions.
#'
#' @return An \code{sf} spatial data frame with 6 region polygon features.
#' @export
#' @examples
#' if (requireNamespace("sf", quietly = TRUE)) {
#'   reg <- tn_regions()
#' }
tn_regions <- function() {
  load_geojson("regions")
}

#' Load Tunisia Governorate Boundaries (tigris-style helper)
#'
#' Loads the 24 Tunisian governorates as an \code{sf} spatial data frame,
#' optionally filtered by region name or code (modeled after
#' \code{tigris::counties()}).
#'
#' @param region Optional character vector. Region name(s) or code(s) to
#'   filter by (case-insensitive partial match).
#'
#' @return An \code{sf} spatial data frame of governorate polygons.
#' @export
#' @examples
#' if (requireNamespace("sf", quietly = TRUE)) {
#'   gov_ne <- tn_governorates(region = "Nord Est")
#'   nrow(gov_ne)
#' }
tn_governorates <- function(region = NULL) {
  geo <- load_geojson("governorates")
  if (!is.null(region)) {
    pat <- .normalize_region_pattern(region)
    keep <- grepl(pat, geo$region_name, ignore.case = TRUE) |
      (as.character(geo$region_code) %in% as.character(region))
    geo <- geo[keep, , drop = FALSE]
  }
  geo
}

#' Load Tunisia Delegation Boundaries (tigris-style helper)
#'
#' Loads the 264 Tunisian delegations as an \code{sf} spatial data frame,
#' optionally filtered by governorate or region (modeled after
#' \code{tigris::tracts()}).
#'
#' @param governorate Optional character vector. Governorate name(s) or code(s)
#'   to filter by (case-insensitive partial match).
#' @param region Optional character vector. Region name(s) or code(s) to
#'   filter by (case-insensitive partial match).
#'
#' @return An \code{sf} spatial data frame of delegation polygons.
#' @export
#' @examples
#' if (requireNamespace("sf", quietly = TRUE)) {
#'   tunis_del <- tn_delegations(governorate = "Tunis")
#'   nrow(tunis_del)
#' }
tn_delegations <- function(governorate = NULL, region = NULL) {
  geo <- load_geojson("delegations")
  if (!is.null(governorate)) {
    pat <- paste(governorate, collapse = "|")
    keep <- grepl(pat, geo$governorate_name, ignore.case = TRUE) |
      (as.character(geo$governorate_code) %in% as.character(governorate))
    geo <- geo[keep, , drop = FALSE]
  }
  if (!is.null(region)) {
    pat <- .normalize_region_pattern(region)
    keep <- grepl(pat, geo$region_name, ignore.case = TRUE) |
      (as.character(geo$region_code) %in% as.character(region))
    geo <- geo[keep, , drop = FALSE]
  }
  geo
}


#' @noRd
.query_ins_dataset <- function(dataset, geography, variables, year, governorate, region, output) {
  env <- new.env(parent = emptyenv())
  if (dataset == "poverty") {
    if (geography != "delegation") {
      stop("dataset = 'poverty' is only available at geography = 'delegation'.", call. = FALSE)
    }
    utils::data("ins_poverty_delegations", package = "tncensus", envir = env)
    df <- env$ins_poverty_delegations
    df$GEOID <- as.character(df$delegation_code)
    df$NAME <- df$delegation_name
    df$year <- 2020L
    id_cols <- c("GEOID", "NAME", "year", "delegation_code", "delegation_name", "delegation_name_ar",
                 "governorate_code", "governorate_name", "region_code", "region_name")
  } else if (dataset == "rne") {
    if (geography == "delegation") {
      utils::data("ins_rne_delegations", package = "tncensus", envir = env)
      df <- env$ins_rne_delegations
      df$GEOID <- as.character(df$delegation_code)
      df$NAME <- df$delegation_name
      id_cols <- c("GEOID", "NAME", "year", "delegation_code", "delegation_name", "delegation_name_ar",
                   "delegation_name_rne", "governorate_code", "governorate_name", "region_code", "region_name")
    } else if (geography == "governorate") {
      utils::data("ins_rne_governorates", package = "tncensus", envir = env)
      df <- env$ins_rne_governorates
      df$GEOID <- as.character(df$governorate_code)
      df$NAME <- df$governorate_name
      id_cols <- c("GEOID", "NAME", "year", "governorate_code", "governorate_name", "governorate_name_ar",
                   "region_code", "region_name")
    } else {
      stop("dataset = 'rne' supports geography = 'delegation' or 'governorate'.", call. = FALSE)
    }
    if (!identical(year, "all") && !is.null(year)) {
      df <- df[df$year %in% as.integer(year), , drop = FALSE]
    }
  } else if (dataset == "ins_annual") {
    if (geography == "governorate") {
      utils::data("ins_governorate_annual", package = "tncensus", envir = env)
      df <- env$ins_governorate_annual
      df$GEOID <- as.character(df$governorate_code)
      df$NAME <- df$governorate_name
      id_cols <- c("GEOID", "NAME", "year", "governorate_code", "governorate_name", "governorate_name_ar",
                   "region_code", "region_name", "source_edition")
    } else if (geography == "national") {
      utils::data("ins_demographics_annual", package = "tncensus", envir = env)
      df <- env$ins_demographics_annual
      df$GEOID <- "TN"
      df$NAME <- "Tunisia"
      id_cols <- c("GEOID", "NAME", "year", "source_edition")
    } else {
      stop("dataset = 'ins_annual' supports geography = 'governorate' or 'national'.", call. = FALSE)
    }
    if (!identical(year, "all") && !is.null(year)) {
      df <- df[df$year %in% as.integer(year), , drop = FALSE]
    }
  } else if (dataset == "pop_estimates") {
    if (geography != "delegation") {
      stop("dataset = 'pop_estimates' supports geography = 'delegation' (use ins_population_estimates directly for communes).", call. = FALSE)
    }
    utils::data("ins_population_estimates", package = "tncensus", envir = env)
    df <- env$ins_population_estimates
    df <- df[df$level == "delegation", , drop = FALSE]
    df$GEOID <- as.character(df$delegation_code)
    df$NAME <- df$delegation_name
    id_cols <- c("GEOID", "NAME", "year", "level", "delegation_code", "delegation_name", "unit_name_ar",
                 "governorate_code", "governorate_name", "governorate_name_ar", "region_code", "region_name")
    if (!identical(year, "all") && !is.null(year)) {
      yrs <- as.integer(year)
      if (any(yrs %in% c(2025L, 2026L))) {
        df <- df[df$year %in% yrs, , drop = FALSE]
      }
    }
  }

  if (!is.null(governorate) && "governorate_name" %in% names(df)) {
    pat <- paste(governorate, collapse = "|")
    keep <- grepl(pat, df$governorate_name, ignore.case = TRUE) |
      (as.character(df$governorate_code) %in% as.character(governorate))
    df <- df[keep, , drop = FALSE]
  }
  if (!is.null(region) && "region_name" %in% names(df)) {
    pat <- .normalize_region_pattern(region)
    keep <- grepl(pat, df$region_name, ignore.case = TRUE) |
      ("region_code" %in% names(df) & as.character(df$region_code) %in% as.character(region))
    df <- df[keep, , drop = FALSE]
  }

  sel <- .rename_and_select_vars(df, id_cols, variables)
  var_names <- setdiff(names(sel$data), id_cols)
  keep_id <- intersect(c("GEOID", "NAME", "year", "governorate_name", "region_name"), names(df))
  wide <- cbind(df[, keep_id, drop = FALSE], sel$data[, var_names, drop = FALSE])
  rownames(wide) <- NULL
  if (output == "wide") return(wide)

  # Reshape to tidy long format
  parts <- lapply(var_names, function(vn) {
    out <- wide[, keep_id, drop = FALSE]
    out$variable <- vn
    out$value <- as.numeric(wide[[vn]])
    out
  })
  res <- do.call(rbind, parts)
  rownames(res) <- NULL
  res
}
