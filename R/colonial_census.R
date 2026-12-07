#' List Tables from Colonial-Era Census and Statistical Publications
#'
#' Returns an index of the tables transcribed from publications digitized on
#' Gallica (BnF): the 1906 census of the European civilian population of
#' Tunisia, the 1931 census of the indigenous (Muslim and Jewish) population,
#' and the \emph{Démographie}, health, public-instruction, communes, justice,
#' prisons, land-registration, posts, public-works, finance, colonisation, agriculture, mutual-credit, labour, commerce, research-institutions and meteorology chapters of the
#' \emph{Statistique générale de la Tunisie} yearbooks (editions 1922--1930, 1935, 1936 and
#' 1939). The yearbooks reprint tables from the 1921, 1926, 1931 and 1936
#' censuses, whose own volumes are not on Gallica, and give yearly vital
#' statistics, expulsions, naturalisations, foreigners' movements,
#' recruitment, hospital activity, the mortality of Tunis, school
#' enrolment, municipal budgets, court cases, the prison population, land registration, postal traffic, railways, mining, the state budget, the public debt, taxpayers, colonisation lotissements and crops. Each
#' table can be loaded with \code{\link{load_colonial_census}}.
#'
#' @return A \code{data.frame} with one row per table and columns
#'   \code{table} (name to pass to \code{load_colonial_census()}),
#'   \code{census} (source: \code{"eur1906"}, \code{"ind1931"}, or
#'   \code{"sgt"} for the yearbooks), \code{table_id} (table number or letter
#'   as printed), \code{title_fr}, \code{title_en}, \code{pages} (printed
#'   pages, or \code{"by edition"} for yearbook series), \code{gallica_ark}
#'   (semicolon-separated when a series spans several volumes),
#'   \code{n_rows}, and \code{value_type} (\code{"count"}, \code{"percent"},
#'   \code{"rate"}, \code{"francs"} for money amounts (francs, centimes
#'   kept), \code{"hectares"} for areas, \code{"millimetres"} for rainfall, \code{"celsius"} for temperatures, or \code{"mixed"} for tables whose
#'   \code{measure} column mixes counts, shares, areas or amounts (a
#'   \code{unit} column then gives each row's unit where printed).
#'
#' @seealso \code{\link{load_colonial_census}}
#' @export
#'
#' @examples
#' idx <- colonial_census_tables()
#' idx[, c("table", "title_en", "n_rows")]
#'
#' # Tables from the 1926 census, reprinted in the yearbooks
#' idx[startsWith(idx$table, "cens1926"), c("table", "title_en")]
colonial_census_tables <- function() {
  path <- system.file("extdata", "colonial", "index.parquet",
                      package = "tncensus")
  if (path == "") {
    stop("Colonial census index not found in package installation.",
         call. = FALSE)
  }
  as.data.frame(arrow::read_parquet(path))
}


#' Load a Table from a Colonial-Era Census or Statistical Publication
#'
#' Loads one table transcribed from the 1906 census of the European civilian
#' population of Tunisia, the 1931 census of the indigenous population, or the
#' \emph{Démographie}, health, public-instruction, communes, justice,
#' prisons, land-registration, posts, public-works, finance, colonisation, agriculture, mutual-credit, labour, commerce, research-institutions and meteorology chapters of the
#' \emph{Statistique générale de la Tunisie} yearbooks (1922--1939), as
#' digitized on Gallica.
#'
#' @param table Character string. Name of the table. Use
#'   \code{\link{colonial_census_tables}()} to list the available tables.
#'
#' @return A tidy \code{data.frame} with one row per cell of the printed
#'   table. Every table has the columns \code{census} (source volume or
#'   yearbook edition), \code{table_id}, \code{source_page} (printed page),
#'   \code{gallica_view} (Gallica page view, for checking a value against the
#'   scan), \code{value} and \code{flag}. Yearbook tables also have
#'   \code{gallica_ark}, and \code{census_year} (census tables) or
#'   \code{year} (yearly series). Geography columns (\code{controle_civil},
#'   \code{annexe}, \code{caidat}, \code{cheikhat}, \code{locality},
#'   \code{commune}) keep the place names as printed. Dimension columns (e.g.
#'   \code{nationality}, \code{religion}, \code{sex}) hold English codes, each
#'   paired with a \code{*_fr} column holding the printed French label.
#'
#' @details
#' The tables were rebuilt from Gallica's word-level OCR or transcribed from
#' the page images, and checked against every printed row and column total.
#' \code{flag} is empty for values as printed, \code{"ocr_corrected"} for
#' values the OCR misread and that were corrected from the scan,
#' \code{"illegible"} for values that could not be read (left \code{NA}),
#' \code{"total_mismatch"} where the printed values do not add up to the
#' printed total (the printed value is kept), \code{"derived_from_totals"}
#' for cells lost in the binding and derived from the printed totals,
#' \code{"not_applicable"} for questions not asked of a group (left
#' \code{NA}), \code{"reprint_corrected"} for values taken from another
#' yearbook edition's printing because this one is misprinted or unreadable,
#' and \code{"row_realigned"} for values printed on the wrong line of a table
#' and stored on the row they belong to (the notes list each case).
#' Printed subtotals and totals are not stored as rows. A printed \code{»} is
#' recorded as 0.
#'
#' In the yearbooks, \code{census} is the edition the value is taken from
#' (\code{"sgt1922"} \ldots \code{"sgt1939"}). Census tables reprinted in
#' several editions are stored once and were compared cell by cell with the
#' reprints. Yearly series take each year from the latest edition that prints
#' it; earlier printings were compared and their differences are listed in the
#' notes.
#'
#' In \code{ind1931_t3_cheikhat_nationality}, Tunis-Ville lists again four
#' groups already counted under Tunis-Banlieue (13,440 people), as the
#' printed footnote explains. These rows have \code{duplicate == 1}; drop
#' them to reproduce the printed totals.
#'
#' Place names are kept as printed. \code{\link{colonial_place_crosswalk}}
#' gives every printed name a canonical spelling and contrôle civil and, where
#' unambiguous, a link to \code{\link{historical_geonames}} (modern name and
#' coordinates).
#' Some figures overlap \code{\link{colonial_european_pop}},
#' \code{\link{colonial_tunisian_pop}} and
#' \code{\link{colonial_age_caidat_1931}}, which come from a different
#' transcription (Ben Salah et al., 2024).
#'
#' The tables are stored as Zstandard-compressed Apache Parquet files in
#' \code{inst/extdata/colonial}. The transcription scripts and per-table
#' notes are in \code{data-raw/colonial_census} and
#' \code{data-raw/yearbook_demography},
#' \code{data-raw/yearbook_health_education} and
#' \code{data-raw/yearbook_other_chapters} in the package repository.
#'
#' @source Régence de Tunis, Direction de l'agriculture, du commerce et de la
#'   colonisation (1907). \emph{Dénombrement de la population européenne
#'   civile en Tunisie au 16 décembre 1906}. Tunis: Imprimerie moderne.
#'   Source gallica.bnf.fr / Bibliothèques de l'Université de Poitiers,
#'   \url{https://gallica.bnf.fr/ark:/12148/bd6t53563851}.
#'
#'   Tunisie, Direction générale de l'intérieur (1932). \emph{Dénombrement de
#'   la population civile indigène (musulmane et israélite) en Tunisie au 22
#'   mars 1931}. Tunis: Impr. J. Aloccio. Source gallica.bnf.fr /
#'   Bibliothèque nationale de France,
#'   \url{https://gallica.bnf.fr/ark:/12148/bpt6k994559s}.
#'
#'   Régence de Tunis (1922--1939). \emph{Statistique générale de la
#'   Tunisie}. Tunis. Source gallica.bnf.fr / Ministère des Affaires
#'   étrangères, \url{https://gallica.bnf.fr/ark:/12148/cb328727346/date}.
#'
#' @seealso \code{\link{colonial_census_tables}}
#' @export
#' @importFrom arrow read_parquet
#'
#' @examples
#' # European population by nationality and locality, 1906
#' loc <- load_colonial_census("eur1906_t2_locality_nationality")
#' head(loc)
#'
#' # Indigenous population by cheikhat, 1931. Drop the four Tunis-Ville rows
#' # that repeat Tunis-Banlieue groups (duplicate == 1) before summing.
#' ch <- load_colonial_census("ind1931_t3_cheikhat_nationality")
#' ch <- ch[ch$duplicate == 0, ]
#' tapply(ch$value, ch$religion, sum)
#'
#' # Muslim births recorded each year, 1918-1939 (Statistique generale)
#' vm <- load_colonial_census("vital_muslim_births_deaths")
#' births <- vm[vm$event == "births", ]
#' tapply(births$value, births$year, sum)
load_colonial_census <- function(table) {
  idx <- colonial_census_tables()
  if (!is.character(table) || length(table) != 1L || !table %in% idx$table) {
    stop(
      sprintf(
        "Table '%s' not found. Use colonial_census_tables() to list tables.",
        paste(table, collapse = ", ")
      ),
      call. = FALSE
    )
  }
  path <- system.file("extdata", "colonial", paste0(table, ".parquet"),
                      package = "tncensus")
  if (path == "") {
    stop(sprintf("Data file for table '%s' not found.", table), call. = FALSE)
  }
  as.data.frame(arrow::read_parquet(path))
}
