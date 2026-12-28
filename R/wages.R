# Loaders for the Tunisian wage tables stored in inst/extdata/wages/:
# the wage grids of the sectoral collective agreements (conventions collectives
# sectorielles), statutory minimum wages, and companion tables.

.wages_dir <- function() {
  d <- system.file("extdata", "wages", package = "tncensus")
  if (!nzchar(d) || !dir.exists(d)) {
    stop("Wage Parquet directory not found in package installation.", call. = FALSE)
  }
  d
}

.wage_table_names <- c("sectors", "wage_grids", "minimum_wages", "allowances", "agreements",
                       "wage_panel", "yearly_reference", "early_wages",
                       "pay_productivity", "sector_productivity")

#' List the Wage Tables (Sectoral Collective Agreements and Minimum Wages)
#'
#' Describes the ten wage tables shipped with the package. The core table,
#' \code{wage_grids}, holds the base wage grids (salaire de base by category and
#' echelon) annexed to the sectoral collective agreements of the private sector,
#' read from the \emph{Journal officiel de la République tunisienne} (JORT)
#' issues that approve each sector's latest amendment (avenant), plus the
#' civil-service grid of decree 97-1832. The grids of earlier agreements are
#' included too: 36 sectors go back to their first collective agreement of
#' 1974-1977, and 8 more to 1983-1987. Each cell keeps the
#' PDF, the PDF page and the JORT page it was read from. The table
#' \code{allowances} holds the allowances and bonuses paid on top of these wages,
#' where the agreements print an amount. The table \code{wage_panel} follows each
#' job from year to year, in current and in 2025 prices. The table
#' \code{early_wages} holds the wages the state set before the collective
#' agreements (1955-1973). The tables \code{pay_productivity} and \code{sector_productivity}
#' compare pay with output per worker, for the country and for 13 sectors.
#'
#' @return A \code{data.frame} with columns \code{table}, \code{n_rows},
#'   \code{source} and \code{description}.
#'
#' @seealso \code{\link{load_wages}}, \code{\link{wage_grid}}
#' @export
#' @examples
#' if (requireNamespace("arrow", quietly = TRUE)) {
#'   wage_tables()
#' }
wage_tables <- function() {
  if (!requireNamespace("arrow", quietly = TRUE)) {
    stop("Package 'arrow' is required to read the wage Parquet files.", call. = FALSE)
  }
  desc <- c(
    sectors = "One row per sector page: sector code, French title, source PDF (URL, SHA-256) and transcription coverage.",
    wage_grids = "Base wage by sector, table, effective date, pay basis, category and echelon, one row per printed cell.",
    minimum_wages = "SMIG since 1974 (48 h and 40 h, monthly and hourly), SMAG and technicity bonus since 2024, and general increases.",
    allowances = "Allowances and bonuses printed in the agreements' text (transport, attendance, basket, ...), one row per amount.",
    agreements = "Legal instruments: conventions and avenants read from the JORT, with their dates and issue.",
    wage_panel = "One row per job (grade of a sector's wage scale) and year: monthly wage at entry, step 10 and last step, nominal and real.",
    yearly_reference = "Minimum wage (SMIG, 48 h and 40 h) and consumer prices (2025 = 100), 1974-2026.",
    early_wages = "Wages set by the state before the collective agreements: minimum wages, farm and fishing wages, wage regulations by trade, public workers' scales, 1955-1973.",
    pay_productivity = "Pay and output per worker by year, 1991-2025: labour share, labour cost per employee, agreed and minimum wages.",
    sector_productivity = "Value added, total pay, labour share and (2019, 2022, 2023) output per worker of 13 sectors, 2015-2025."
  )
  src <- c(
    sectors = "Index of the documents read", wage_grids = "JORT scans",
    minimum_wages = "JORT, decrees of 1974 to 2026",
    allowances = "JORT", agreements = "JORT", wage_panel = "Computed from wage_grids and minimum_wages",
    yearly_reference = "JORT; INS and World Bank for prices",
    early_wages = "JORT, orders and decrees of 1956 to 1973",
    pay_productivity = "INS national accounts; World Bank and ILO; wage_panel",
    sector_productivity = "INS national accounts; labour force survey (ILO); wage_panel"
  )
  n <- vapply(.wage_table_names, function(t) {
    nrow(arrow::read_parquet(file.path(.wages_dir(), paste0(t, ".parquet")), as_data_frame = FALSE))
  }, integer(1))
  data.frame(table = .wage_table_names, n_rows = unname(n), source = unname(src[.wage_table_names]),
             description = unname(desc[.wage_table_names]), stringsAsFactors = FALSE)
}

#' Load a Wage Table
#'
#' Reads one of the wage tables listed by \code{\link{wage_tables}}.
#'
#' The \code{wage_grids} table has one row per printed cell, with columns
#' \code{sector} (English code), \code{page_id}, \code{instrument},
#' \code{avenant}, \code{signed}, \code{approved}, \code{jort_no},
#' \code{jort_date}, \code{lang}, \code{table_no} (as printed, with a suffix
#' where one printed table was split by pay basis), \code{effective_date}
#' (\code{NA} where no year is printed),
#' \code{pay_basis} (\code{"hourly"}, \code{"monthly"} or \code{"daily"}),
#' \code{regime_hours} (48 or 40 where the table says so), \code{staff_group}
#' (the staff group, staff body, kind of establishment or enterprise size a table is printed for),
#' \code{category} and \code{subcategory} (as printed), \code{row_order},
#' \code{echelon} (as printed; some tables head their columns with seniority
#' ranges or a single rate), \code{seniority_printed} and \code{seniority_years} (cumulative seniority
#' printed under the echelon), \code{years_in_echelon_printed} (years to spend
#' in the echelon, where printed),
#' \code{value} (Tunisian dinars), \code{unit}, \code{flag}
#' (\code{"not_printed"}, \code{"illegible"}, \code{"misprint_confirmed"}:
#' printed value that breaks the grid's pattern, kept as printed; or
#' \code{"resolved_by_check"}: a digit the scan cannot settle, set to the only
#' value consistent with the other years' grids or with the other language edition),
#' \code{read_from} (\code{"image"}: typed from the scan; \code{"text_layer"}:
#' copied from a digital PDF; \code{"ocr"}: machine-read from the scan),
#' \code{supplement_1981} (\code{"included"} or \code{"excluded"}: whether the
#' printed wages contain the supplement described below, as the table's footnote says;
#' \code{NA} if it says nothing), \code{pdf_file},
#' \code{pdf_page}, \code{jort_page} and \code{table_title}.
#'
#' @section Earlier agreements read by machine:
#' The first agreements (1974-1977) were typed from the scan. The later ones of
#' 49 sectors (1983-2025) were read by two OCR engines
#' and checked against the neighbouring grids; one wrong cell was found in 1,344
#' compared with the scan. In the faded issues of July 1999, 1,750 cells were
#' set to the regular raise of their row (\code{"resolved_by_check"}). A few printed tables may be missing, so an
#' agreement can have fewer grids than it prints: compare years within the same
#' table, not a sector's lowest or mean wage. A later agreement
#' can also replace a grid already published for the same or a later date (vehicle
#' rental, 2016): compare \code{approved}.
#'
#' @section Comparing wages before and after 1993-1994:
#' Decrees 81-437 and 82-501 created a wage supplement (indemnité complémentaire
#' provisoire) that the older grids leave out and the later ones include: from May
#' 1993 in construction, banks and most other sectors, from May 1994 in textile and knitwear. A series that ignores
#' \code{supplement_1981} shows a false jump of 146 to 168 millimes an hour.
#' The banks grids also absorb,
#' from May 1996, the allowance created in 1991 (57 to 150 dinars a month). Textile has both versions of the May 1994
#' and May 1995 grids (avenants 4 and 5), which measures it cell by cell.
#'
#' @section Allowances:
#' The \code{allowances} table has one row per amount printed in the
#' text of the agreements, from 1974 to the latest one of each sector
#' (\code{n_allowance_amounts} in \code{agreements} is 0 where an agreement prints none): \code{allowance} (type, e.g.
#' \code{"transport"}, \code{"attendance"}, \code{"basket"},
#' \code{"retirement"}), \code{article}, \code{effective_date},
#' \code{staff_group} (\code{"all"} or the group as the article defines it),
#' \code{regime_hours}, \code{value}, \code{unit}, \code{flag}, \code{label}
#' (the name as printed), \code{note} (conditions, and whether amounts set by
#' decree are included), the page it was read from, and \code{in_text_layer}
#' (\code{"yes"} where the PDF's own text confirms the amount). Mind the unit:
#' most are \code{"TND/month"}, but some are per day or week, in months of wage, or
#' percentages; \code{"TND"} alone is paid once. Types ending in \code{_increase} are amounts
#' added to an allowance, not its level, and types ending in \code{_minimum} and \code{_maximum} are lower and upper limits.
#' An allowance missing from an agreement is not zero: an avenant only restates the articles it
#' changes, so the amount of an earlier agreement usually still holds. The wording of
#' \code{staff_group} follows each agreement and can change from one to the next.
#'
#' @section Yearly panel:
#' \code{wage_panel} has one row per job (\code{job_id}: a grade of a sector's wage
#' scale) and calendar year. Wages are averages of the year by days, in dinars a
#' month, whatever the pay basis: \code{wage_entry} (first step), \code{wage_step10}
#' and \code{wage_top} (last step; new steps were added over time, see
#' \code{n_steps}). They include the 1981-82 supplement in every year from 1981 on;
#' \code{supplement_added} is the part added where the grid leaves it out.
#' \code{real_entry}, \code{real_step10} and \code{real_top} are in 2025 prices.
#' \code{status} says where the wage comes from: \code{"new"} (a grid takes effect
#' that year), \code{"carried"} (the last grid still applies), \code{"decreed"}
#' (1975-1982: the last grid plus the raises that decrees gave to every wage) or
#' \code{"gap"} (unknown, wages are \code{NA}, reason in \code{gap_reason}).
#' Hourly wages are converted at 208 hours a month (48 a week) or 173.33 (40);
#' \code{hours_source} is \code{"inferred"} where the agreement does not state the
#' week. \code{months_covered} is below 12 in the first year of a job and after a
#' gap: the average covers those months only. \code{linked} is filled where a job
#' was followed across a change of scale or wording. \code{smig_month} is the
#' minimum wage for the same working week and \code{entry_to_smig} the ratio to
#' it; \code{below_smig} is 1 where the printed wage of December is under it, in
#' which case the minimum wage is what is due. These are legal minimums, not
#' earnings, and allowances are not included.
#'
#' @section Wages before the collective agreements:
#' \code{early_wages} has one row per amount printed in the orders and decrees of
#' 1956-1971. \code{series} says what it is: \code{"minimum_wage"} (lowest legal pay, by
#' zone), \code{"general_raise"} (a raise given to every wage), \code{"farm_premium"} and
#' \code{"farm_relative_minimum"} (percentages of the farm minimum), \code{"farm_occupation"}
#' and \code{"fishing_occupation"} (minimum and average wages by job, used to compute
#' accident benefits), \code{"wage_regulation"} and \code{"regulation_allowance"} (minimum wages
#' and allowances by job in one trade and region), and \code{"wage_scale"} (the index
#' scale of road transport). Amounts are in dinars; those printed in francs before
#' November 1958 are divided by 1,000. Mind \code{rate_base}: \code{"1944"} means a rate to
#' which the raises decreed from 1946 to 1955 must be added, so it is \strong{not} the
#' wage paid and cannot be compared with \code{"current"} rates. \code{"wage_regulation"}
#' covers the trades whose text was published in these years; an addition
#' (\code{instrument} "Additif...") prints only the jobs it changes. \code{job_fr} gives
#' the French wording.
#'
#' @section Pay and productivity:
#' \code{pay_productivity} has one row per year. \code{output_per_worker_real} is GDP in
#' 2015 dinars per employed person and year. \code{compensation_mTND} is the pay of
#' employees in the national accounts, employers' social contributions included, and
#' \code{labour_share_pct} its share of value added. \code{labour_share_adjusted_pct} counts the
#' self-employed at an employee's pay; \code{corporate_labour_share_pct} is the share in
#' non-financial companies, which that question does not affect.
#' \code{labour_cost_per_employee_month} is in current dinars; the columns ending in
#' \code{_real} other than output are in 2025 prices, by consumer prices.
#' \code{agreed_entry_wage_real} is the median entry wage of the 399 jobs of \code{wage_panel}
#' observed every year from 1976 to 2024. The accounts change base in 2006 and 2015
#' (\code{accounts_base}): do not read a trend across these years. Before 2006 value added
#' is at factor cost. The number of employees is an ILO estimate, and the last two years of the
#' accounts are provisional.
#'
#' \code{sector_productivity} has one row per sector and year, 2015-2025, with its own sector codes,
#' broader than those of the other tables. Employment comes from
#' the labour force surveys of 2019, 2022 and 2023, so output per worker exists for these
#' years only, in current dinars a month. \code{agreed_entry_wage_index} (2019 = 100) follows the jobs of the
#' matching agreements (\code{finance}: insurance only, to 2021; \code{hotels_restaurants}: hotels only). In agriculture, trade and
#' transport 41 to 60 percent of workers are self-employed, so the adjusted share there
#' depends on what they are assumed to earn. Pay in hotels and restaurants
#' jumps 48 percent in 2023 in the accounts. A low labour share does not
#' by itself mean underpayment: capital and natural resources also earn a share.
#'
#' @param table One of \code{"sectors"}, \code{"wage_grids"},
#'   \code{"minimum_wages"}, \code{"allowances"}, \code{"agreements"},
#'   \code{"wage_panel"}, \code{"yearly_reference"}, \code{"early_wages"},
#'   \code{"pay_productivity"}, \code{"sector_productivity"}.
#' @param sector Optional character vector of sector codes (see
#'   \code{load_wages("sectors")}) to keep.
#'
#' @return A \code{data.frame}.
#' @seealso \code{\link{wage_tables}}, \code{\link{wage_grid}}
#' @export
#' @examples
#' if (requireNamespace("arrow", quietly = TRUE)) {
#'   smig <- load_wages("minimum_wages")
#'   subset(smig, measure == "smig" & pay_basis == "monthly")
#'   tex <- load_wages("wage_grids", sector = "textile")
#'   head(tex)
#'   al <- load_wages("allowances", sector = "textile")
#'   subset(al, allowance == "transport", c(effective_date, staff_group, value, unit))
#'   p <- load_wages("wage_panel", sector = "textile")
#'   subset(p, job_id == "textile_001", c(year, status, wage_entry, real_entry))
#' }
load_wages <- function(table, sector = NULL) {
  if (!requireNamespace("arrow", quietly = TRUE)) {
    stop("Package 'arrow' is required to read the wage Parquet files.", call. = FALSE)
  }
  if (!is.character(table) || length(table) != 1L || !(table %in% .wage_table_names)) {
    stop(sprintf("'table' must be one of: %s", paste(.wage_table_names, collapse = ", ")), call. = FALSE)
  }
  df <- as.data.frame(arrow::read_parquet(file.path(.wages_dir(), paste0(table, ".parquet"))),
                      stringsAsFactors = FALSE)
  if (!is.null(sector)) {
    if (!"sector" %in% names(df)) {
      stop(sprintf("Table '%s' has no 'sector' column.", table), call. = FALSE)
    }
    unknown <- setdiff(sector, df$sector)
    if (length(unknown) > 0L) {
      stop(sprintf("Unknown sector code(s): %s", paste(unknown, collapse = ", ")), call. = FALSE)
    }
    df <- df[df$sector %in% sector, , drop = FALSE]
  }
  rownames(df) <- NULL
  df
}

#' Wage Grid of a Sector in Wide Form
#'
#' Returns one printed wage grid as a category-by-echelon matrix-like data
#' frame, as it appears in the official gazette.
#'
#' @param sector A sector code (see \code{load_wages("sectors")}).
#' @param effective_date Optional date (or \code{"YYYY-MM-DD"} string): the grid
#'   in force on that date, i.e. the latest transcribed grid with an effective
#'   date on or before it. Where raises were never
#'   published (2008-2011 in banks), that grid can be out of date: a warning says
#'   so when it is more than three years older than the date and a later grid
#'   exists. Defaults to the latest grid (or the undated grids, for a
#'   sector whose grids print no year).
#' @param pay_basis \code{"monthly"}, \code{"hourly"} or \code{"daily"}.
#'   Defaults to the first basis available for the sector, in that order.
#' @param table_no Optional printed table number, to pick one grid when several
#'   share a date and basis (e.g. one per staff group).
#'
#' @return A \code{data.frame} with columns \code{category},
#'   \code{subcategory} and one column per echelon (\code{e0}, \code{e1}, ...),
#'   with attributes \code{effective_date}, \code{pay_basis},
#'   \code{table_no} and \code{source}.
#' @seealso \code{\link{load_wages}}
#' @export
#' @examples
#' if (requireNamespace("arrow", quietly = TRUE)) {
#'   wage_grid("textile", effective_date = "2025-06-30", pay_basis = "hourly")
#' }
wage_grid <- function(sector, effective_date = NULL, pay_basis = NULL, table_no = NULL) {
  g <- load_wages("wage_grids", sector = sector)
  if (is.null(pay_basis)) {
    pay_basis <- intersect(c("monthly", "hourly", "daily"), g$pay_basis)[1]
  }
  g <- g[g$pay_basis == pay_basis, , drop = FALSE]
  if (nrow(g) == 0L) {
    stop(sprintf("No %s grid for sector '%s'.", pay_basis, sector), call. = FALSE)
  }
  if (!is.null(effective_date)) {
    on <- as.Date(effective_date)
    dates <- sort(unique(as.Date(g$effective_date[!is.na(g$effective_date)])))
    dates <- dates[dates <= on]
    if (length(dates) == 0L) {
      stop(sprintf("No grid in force on %s for sector '%s'.", format(on), sector), call. = FALSE)
    }
    later <- any(as.Date(g$effective_date) > on, na.rm = TRUE)
    if (later && as.numeric(on - max(dates)) > 3 * 365.25) {
      warning(sprintf("The latest transcribed grid before %s dates from %s; avenants in between may be missing.",
                      format(on), format(max(dates))), call. = FALSE)
    }
    g <- g[!is.na(g$effective_date) & as.Date(g$effective_date) == max(dates), , drop = FALSE]
  } else if (any(!is.na(g$effective_date))) {
    g <- g[!is.na(g$effective_date) & g$effective_date == max(g$effective_date, na.rm = TRUE), , drop = FALSE]
  }
  if (!is.null(table_no)) {
    g <- g[g$table_no %in% table_no, , drop = FALSE]
  }
  # a grid replaced by a later avenant for the same date (textile 1994, 1995): keep the later one
  if (!anyNA(g$approved)) {
    last <- stats::ave(as.numeric(as.Date(g$approved)), g$table_no, FUN = max)
    g <- g[as.numeric(as.Date(g$approved)) == last, , drop = FALSE]
  }
  tabs <- unique(g$table_no)
  if (length(tabs) > 1L) {
    stop(sprintf("Several tables match (%s); choose one with 'table_no'.", paste(tabs, collapse = ", ")),
         call. = FALSE)
  }
  g <- g[order(g$row_order), , drop = FALSE]
  ech <- unique(g$echelon)
  rows <- unique(g[, c("row_order", "category", "subcategory")])
  out <- rows[, c("category", "subcategory")]
  for (e in ech) {
    sub <- g[g$echelon == e, , drop = FALSE]
    out[[paste0("e", e)]] <- sub$value[match(rows$row_order, sub$row_order)]
  }
  rownames(out) <- NULL
  attr(out, "effective_date") <- g$effective_date[1]
  attr(out, "pay_basis") <- pay_basis
  attr(out, "table_no") <- tabs
  attr(out, "source") <- sprintf("%s, page %s (JORT n. %s, %s, p. %s)", g$pdf_file[1], g$pdf_page[1],
                                 g$jort_no[1], g$jort_date[1], g$jort_page[1])
  out
}
