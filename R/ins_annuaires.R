# Loaders for the full 21-chapter INS Annuaire Statistique de la Tunisie
# corpus (18 editions, 2001-2021) stored in inst/extdata/ins_annuaires/.

.ins_annuaire_dir <- function() {
  d <- system.file("extdata", "ins_annuaires", package = "tncensus")
  if (!nzchar(d) || !dir.exists(d)) {
    stop(
      "INS Annuaire Parquet directory not found in package installation.",
      call. = FALSE
    )
  }
  d
}

#' List Available INS Statistical Yearbook Chapters (2001--2021)
#'
#' Summarizes all 21 thematic chapters extracted from the 18 editions of the
#' INS *Annuaire statistique de la Tunisie* (2001--2021), including edition
#' span, table counts, cell counts, and reference-year coverage.
#'
#' @return A \code{data.frame} with one row per chapter and columns:
#'   \code{chapter}, \code{n_editions}, \code{edition_min}, \code{edition_max},
#'   \code{n_tables}, \code{n_cells}, \code{year_min}, and \code{year_max}.
#'
#' @seealso \code{\link{ins_annuaire_tables}}, \code{\link{load_ins_annuaire}}
#' @export
#' @examples
#' if (requireNamespace("arrow", quietly = TRUE)) {
#'   ins_annuaire_chapters()
#' }
ins_annuaire_chapters <- function() {
  cat_df <- ins_annuaire_tables()
  chs <- sort(unique(cat_df$chapter))
  rows <- lapply(chs, function(ch) {
    sub <- cat_df[cat_df$chapter == ch, , drop = FALSE]
    ymin <- suppressWarnings(min(sub$year_min, na.rm = TRUE))
    ymax <- suppressWarnings(max(sub$year_max, na.rm = TRUE))
    data.frame(
      chapter = ch,
      n_editions = length(unique(sub$edition)),
      edition_min = min(sub$edition, na.rm = TRUE),
      edition_max = max(sub$edition, na.rm = TRUE),
      n_tables = nrow(sub),
      n_cells = sum(sub$n_cells, na.rm = TRUE),
      year_min = if (is.finite(ymin)) as.integer(ymin) else NA_integer_,
      year_max = if (is.finite(ymax)) as.integer(ymax) else NA_integer_,
      stringsAsFactors = FALSE
    )
  })
  out <- do.call(rbind, rows)
  rownames(out) <- NULL
  out
}

#' Browse or Search the INS Statistical Yearbook Table Catalog (2001--2021)
#'
#' Returns the catalog of all extracted tables across all 21 chapters and 18
#' editions of the INS *Annuaire statistique de la Tunisie* (2001--2021).
#'
#' @param chapter Optional character vector of chapter slugs to filter by
#'   (see \code{\link{ins_annuaire_chapters}}).
#' @param edition Optional integer vector of yearbook editions (e.g., \code{2021L}).
#' @param search Optional regular expression matched case-insensitively against
#'   \code{table_title_fr}.
#'
#' @return A \code{data.frame} listing matching tables with \code{chapter},
#'   \code{edition}, \code{table_id}, \code{page}, \code{table_title_fr},
#'   \code{unit}, \code{n_rows}, \code{n_cols}, \code{n_cells},
#'   \code{year_min}, and \code{year_max}.
#'
#' @seealso \code{\link{ins_annuaire_chapters}}, \code{\link{load_ins_annuaire}}
#' @export
#' @examples
#' if (requireNamespace("arrow", quietly = TRUE)) {
#'   ins_annuaire_tables(chapter = "agriculture", edition = 2021)
#'   ins_annuaire_tables(search = "cereal|ble")
#' }
ins_annuaire_tables <- function(chapter = NULL, edition = NULL, search = NULL) {
  if (!requireNamespace("arrow", quietly = TRUE)) {
    stop("Package 'arrow' is required to read INS Annuaire Parquet files.", call. = FALSE)
  }
  path <- file.path(.ins_annuaire_dir(), "catalog.parquet")
  df <- as.data.frame(arrow::read_parquet(path), stringsAsFactors = FALSE)

  if (!is.null(chapter)) {
    df <- df[df$chapter %in% chapter, , drop = FALSE]
  }
  if (!is.null(edition)) {
    df <- df[df$edition %in% as.integer(edition), , drop = FALSE]
  }
  if (!is.null(search)) {
    keep <- grepl(search, df$table_title_fr, ignore.case = TRUE)
    df <- df[keep, , drop = FALSE]
  }
  rownames(df) <- NULL
  df
}

#' Load Structured Tables from an INS Statistical Yearbook Chapter (2001--2021)
#'
#' Reads one thematic chapter of the INS *Annuaire statistique de la Tunisie*
#' (2001--2021) from its Parquet archive in tidy long format.
#'
#' @param chapter Character scalar naming one of the 21 chapters returned by
#'   \code{\link{ins_annuaire_chapters}} (e.g., \code{"agriculture"},
#'   \code{"energy"}, \code{"health"}, \code{"national_accounts"},
#'   \code{"state_budget"}, \code{"education_culture"}, \code{"tourism"}).
#' @param table_id Optional character vector of printed table IDs (e.g.,
#'   \code{"7.1"} or \code{"17.1"}) to filter by.
#' @param edition Optional integer vector of yearbook editions (e.g.,
#'   \code{2021L} or \code{2015:2021}).
#' @param latest_only Logical; if \code{TRUE}, when the same
#'   \code{(table_id, row_label, col_header)} appears across overlapping
#'   editions, keeps only the value from the most recent edition. Defaults to
#'   \code{FALSE} (returns all vintages).
#'
#' @return A \code{data.frame} with columns:
#'   \code{chapter}, \code{edition}, \code{page}, \code{table_id},
#'   \code{table_title_fr}, \code{unit}, \code{row_label}, \code{col_header},
#'   \code{year}, \code{value}, \code{value_raw}, and \code{is_total}.
#'
#' @seealso \code{\link{ins_annuaire_chapters}},
#'   \code{\link{ins_annuaire_tables}},
#'   \code{\link{ins_demographics_annual}},
#'   \code{\link{ins_governorate_annual}}
#' @export
#' @examples
#' if (requireNamespace("arrow", quietly = TRUE)) {
#'   ag <- load_ins_annuaire("agriculture", table_id = "7.1", edition = 2021)
#'   head(ag)
#' }
load_ins_annuaire <- function(chapter, table_id = NULL, edition = NULL, latest_only = FALSE) {
  if (!requireNamespace("arrow", quietly = TRUE)) {
    stop("Package 'arrow' is required to read INS Annuaire Parquet files.", call. = FALSE)
  }
  if (!is.character(chapter) || length(chapter) != 1L || !nzchar(chapter)) {
    stop("'chapter' must be a single non-empty character string.", call. = FALSE)
  }
  path <- file.path(.ins_annuaire_dir(), paste0(chapter, ".parquet"))
  if (!file.exists(path)) {
    avail <- ins_annuaire_chapters()$chapter
    stop(
      sprintf(
        "Unknown INS Annuaire chapter '%s'. Available chapters: %s",
        chapter, paste(avail, collapse = ", ")
      ),
      call. = FALSE
    )
  }

  df <- as.data.frame(arrow::read_parquet(path), stringsAsFactors = FALSE)
  if (!is.null(table_id)) {
    df <- df[df$table_id %in% as.character(table_id), , drop = FALSE]
  }
  if (!is.null(edition)) {
    df <- df[df$edition %in% as.integer(edition), , drop = FALSE]
  }
  if (isTRUE(latest_only) && nrow(df) > 0L) {
    df <- df[order(df$edition, decreasing = TRUE), , drop = FALSE]
    key <- paste(df$table_id, df$row_label, df$col_header, sep = "\r")
    df <- df[!duplicated(key), , drop = FALSE]
    df <- df[order(df$table_id, df$year, df$row_label), , drop = FALSE]
  }
  rownames(df) <- NULL
  df
}
