skip_if_not_installed("arrow")

test_that("wage_tables lists the ten shipped tables", {
  wt <- wage_tables()
  expect_equal(wt$table, c("sectors", "wage_grids", "minimum_wages", "allowances", "agreements",
                           "wage_panel", "yearly_reference", "early_wages", "pay_productivity",
                           "sector_productivity"))
  expect_true(all(wt$n_rows > 0L))
  files <- sub("\\.parquet$", "", list.files(system.file("extdata", "wages", package = "tncensus"),
                                              pattern = "\\.parquet$"))
  expect_setequal(files, wt$table)
})

test_that("wage_grids cells are well formed and traceable to their scan", {
  g <- load_wages("wage_grids")
  expect_true(all(c("sector", "effective_date", "pay_basis", "category", "echelon", "value",
                    "flag", "pdf_file", "pdf_page") %in% names(g)))
  expect_true(all(g$pay_basis %in% c("hourly", "monthly", "daily")))
  expect_true(all(is.na(g$flag) | g$flag %in% c("not_printed", "illegible", "misprint_confirmed", "resolved_by_check")))
  expect_true(all(is.na(g$value) == g$flag %in% c("not_printed", "illegible")))
  expect_true(all(g$value > 0, na.rm = TRUE))
  expect_true(all(is.na(g$effective_date) | grepl("^\\d{4}-\\d{2}-\\d{2}$", g$effective_date)))
  expect_false(anyNA(g$pdf_page))
  expect_true(all(g$read_from %in% c("image", "text_layer", "ocr")))
  s <- load_wages("sectors")
  expect_true(all(g$sector %in% s$sector))
  expect_equal(sum(s$n_cells, na.rm = TRUE), nrow(g))
})

test_that("textile grids match the printed JORT values", {
  tex <- load_wages("wage_grids", sector = "textile")
  v <- function(date, basis, cat, ech) {
    tex$value[tex$effective_date == date & tex$pay_basis == basis &
                paste(tex$category, ifelse(is.na(tex$subcategory), "", tex$subcategory), sep = ";") == cat & tex$echelon == ech]
  }
  expect_equal(v("2024-01-01", "hourly", "I;", "0"), 2.850)
  expect_equal(v("2025-01-01", "hourly", "IV;2", "20"), 4.633)
  expect_equal(v("2026-01-01", "hourly", "III;3", "12"), 4.363)
  w <- wage_grid("textile", effective_date = "2025-06-30", pay_basis = "hourly")
  expect_equal(attr(w, "effective_date"), "2025-01-01")
  expect_equal(nrow(w), 7L)
  expect_equal(w$e0[1], 3.035)
})

test_that("historical textile grids are linked and the 1981-82 supplement is flagged", {
  w74 <- wage_grid("textile", "1975-01-01", "hourly")
  expect_equal(attr(w74, "effective_date"), "1974-06-01")
  expect_equal(w74$e0, c(0.130, 0.145, 0.160, 0.170, 0.180, 0.220, 0.250))
  # the convention's scale: +60 % over 16 echelons in every category
  expect_equal(w74$e16 / w74$e0, rep(1.6, 7), tolerance = 1e-3)
  # avenant 5 replaced avenant 4's grid of the same date, adding the supplement
  w94 <- wage_grid("textile", "1994-05-01", "hourly")
  expect_equal(w94$e0[1], 0.749)
  g <- load_wages("wage_grids", sector = "textile")
  g <- g[g$effective_date == "1994-05-01", ]
  a4 <- g[g$avenant == "4", ]; a5 <- g[g$avenant == "5", ]
  expect_true(all(a4$supplement_1981 == "excluded") && all(a5$supplement_1981 == "included"))
  expect_setequal(round(1000 * (a5$value - a4$value)), c(146, 156, 168))
  # no banks grid is known between May 2007 and May 2012
  expect_warning(wage_grid("banks", "2011-06-01"), "may be missing")
})

test_that("grids of 2011-2017 match the printed JORT values", {
  expect_equal(wage_grid("textile", "2012-06-01", "hourly")$e0, c(1.625, 1.718, 1.984, 2.025, 2.108, 2.253, 2.323))
  expect_equal(range(wage_grid("construction", "2017-05-01", "monthly")$e1), c(433.515, 1444.285))
  b <- load_wages("wage_grids", sector = "banks")
  b <- b[b$effective_date == "2016-05-01", ]
  expect_equal(range(b$value[b$echelon == unique(b$echelon)[1]]), c(1032.106, 2231.526))
  # misprints carried from table to table since 2014 are kept and flagged
  expect_equal(sum(b$flag %in% "misprint_confirmed"), 3L)
})

test_that("grids recovered from incomplete downloads match the printed JORT values", {
  expect_equal(wage_grid("construction", "2014-05-01", "hourly")[[3]],
               c(1.784, 1.860, 1.967, 2.058, 2.157, 2.280, 2.444, 2.618, 2.784, 3.017))
  expect_equal(range(wage_grid("construction", "2018-05-01", "monthly")$e1), c(461.694, 1538.164))
  expect_equal(range(wage_grid("construction", "2019-05-01", "monthly")$e11), c(503.067, 1734.777))
  expect_equal(wage_grid("textile", "2021-09-01", "hourly")$e0, c(2.501, 2.644, 3.054, 3.117, 3.245, 3.468, 3.576))
  a <- wage_grid("textile", "2021-09-01", "monthly")
  b <- wage_grid("textile", "2022-05-01", "monthly")
  expect_equal(b$e20 / a$e20, rep(1.07, 18), tolerance = 1e-5)
  k <- load_wages("wage_grids", sector = "banks")
  k <- k[k$effective_date == "2015-05-01", ]
  expect_equal(range(k$value[k$echelon == k$echelon[1]]), c(927.106, 2050.526))
})

test_that("textile grids of 2014-2020 match the printed JORT values", {
  e0 <- function(d) wage_grid("textile", d, "hourly")$e0
  expect_equal(e0("2014-05-01"), c(1.722, 1.821, 2.103, 2.146, 2.235, 2.388, 2.462))
  expect_equal(e0("2016-08-01"), c(1.935, 2.046, 2.363, 2.412, 2.511, 2.684, 2.767))
  expect_equal(e0("2018-01-01"), c(2.051, 2.168, 2.505, 2.556, 2.661, 2.845, 2.933))
  expect_equal(e0("2019-01-01"), c(2.195, 2.320, 2.680, 2.735, 2.848, 3.044, 3.138))
  expect_equal(e0("2020-01-01"), c(2.348, 2.483, 2.868, 2.927, 3.047, 3.257, 3.358))
  expect_equal(range(wage_grid("textile", "2019-01-01", "monthly")$e20), c(478.457, 1059.319))
  # the September 2021 raise is 6.5 % of the January 2020 grid
  a <- wage_grid("textile", "2020-01-01", "monthly")
  b <- wage_grid("textile", "2021-09-01", "monthly")
  expect_equal(b$e20 / a$e20, rep(1.065, 18), tolerance = 1e-5)
})

test_that("historical construction and banks grids match the printed JORT values", {
  h <- wage_grid("construction", "1990-06-01", "hourly")
  expect_equal(h[[ncol(h)]], c(0.441, 0.469, 0.481, 0.500, 0.527, 0.568, 0.628, 0.641, 0.661))
  m74 <- wage_grid("construction", "1975-01-01", "monthly")
  # the 1974 scale is +5 % of the starting wage per echelon
  expect_equal(m74$e11 / m74$e1, rep(1.5, 19), tolerance = 5e-3)
  m <- wage_grid("construction", "2007-05-01", "monthly")
  expect_equal(dim(m)[1], 19L)
  expect_equal(range(m$e1), c(265.108, 780.418))
  b <- load_wages("wage_grids", sector = "banks")
  lowest <- function(d) min(b$value[b$effective_date == d], na.rm = TRUE)
  expect_equal(lowest("1975-01-01"), 47.080)
  expect_equal(lowest("1983-01-01"), 81.106)
  # May 1996: the 17.500 raise plus the 57.000 allowance of 1991, now inside the grid
  expect_equal(lowest("1996-05-01") - lowest("1995-05-01"), 74.5)
  # stated only in the Arabic edition of the 1983 issue
  expect_equal(unique(b$supplement_1981[b$effective_date == "1983-01-01"]), "excluded")
  co <- load_wages("wage_grids", sector = "construction")
  old <- co$effective_date > "1975-01-01" & co$effective_date < "1993-05-01"
  expect_equal(unique(co$supplement_1981[old]), "excluded")
})

test_that("minimum wages reproduce decree 2026-67 and 2026-66", {
  mw <- load_wages("minimum_wages")
  smig <- function(date, regime, basis) {
    mw$value[mw$measure == "smig" & mw$effective_date == date & mw$regime_hours == regime &
               mw$pay_basis == basis]
  }
  expect_equal(smig("2026-01-01", "48", "monthly"), 554.736)
  expect_equal(smig("2028-01-01", "40", "hourly"), 2.986)
  for (d in c("2026-01-01", "2027-01-01", "2028-01-01")) {
    expect_equal(smig(d, "48", "monthly") / smig(d, "48", "hourly"), 208, tolerance = 1e-3)
  }
  expect_equal(mw$value[mw$measure == "smag" & mw$effective_date == "2027-01-01"], 22.400)
})

test_that("loaders reject bad arguments", {
  expect_error(load_wages("nope"), "must be one of")
  expect_error(load_wages("wage_grids", sector = "no_such_sector"), "Unknown sector")
  expect_error(wage_grid("textile", effective_date = "1970-01-01", pay_basis = "hourly"), "No grid in force")
})

test_that("every wage, minimum wage and agreement comes from the official gazette", {
  g <- load_wages("wage_grids")
  expect_false(any(is.na(g$jort_no) | is.na(g$jort_date)))
  al <- load_wages("allowances")
  expect_false(any(is.na(al$jort_no) | is.na(al$jort_date) | is.na(al$jort_page)))
  for (t in c("minimum_wages", "agreements")) {
    x <- load_wages(t)
    expect_true(all(x$source == "JORT"))
    expect_false(any(is.na(x$jort_no) | is.na(x$jort_date)))
  }
})

test_that("minimum wages of decrees 2024-419 and 2024-420 and cafe grids match the printed JORT values", {
  mw <- load_wages("minimum_wages")
  v <- function(m, d, b, r = NA) mw$value[mw$measure == m & mw$effective_date == d & mw$pay_basis == b & mw$regime_hours %in% r]
  expect_equal(v("smig", "2024-05-01", "monthly", "48"), 491.504)
  expect_equal(v("smig", "2024-05-01", "hourly", "40"), 2.409)
  expect_equal(v("smag", "2025-01-01", "daily"), 20.320)
  g <- load_wages("wage_grids", sector = "cafes_restaurants")
  expect_equal(sum(g$effective_date >= "1999-01-01"), 1872L)
  expect_equal(sum(g$pdf_file == "ar_1996_086.pdf"), 312L)
  cell <- function(d, s, cat, e) g$value[g$effective_date == d & g$staff_group == s & g$category == cat & g$echelon == e]
  expect_equal(cell("2008-09-01", "cafes_class_1", "8", "12"), 285.141)
  expect_equal(cell("2009-07-01", "medium_small", "1", "12"), 467.821)
  expect_equal(cell("2010-07-01", "large", "4", "2"), 393.040)
})

test_that("machine-read grids of earlier agreements match the printed JORT values", {
  g <- load_wages("wage_grids")
  col <- function(pdf, table, ech, n) {
    x <- g[g$pdf_file == pdf & g$table_no == table & g$echelon == ech, ]
    x$value[order(x$row_order)][seq_len(n)]
  }
  expect_equal(col("ar-1999-1041.pdf", "1", "1", 6), c(1.103, 1.238, 1.316, 1.379, 1.459, 1.529))
  cell <- function(pdf, table, cat, ech) {
    g$value[g$pdf_file == pdf & g$table_no == table & g$category == cat & g$echelon == ech]
  }
  expect_equal(cell("ar-2000-1002.pdf", "2", "7", "2"), 1.553)
  expect_equal(cell("ar-1999-1045.pdf", "4", "15", "11"), 474.364)
  expect_equal(cell("ar-2002-1013.pdf", "2", "15", "12"), 466.007)
  expect_equal(cell("ar-2017-0041.pdf", "1", "17", "16"), 1414.456)
  # agreements of 1996-1999, read in whole issues (one pdf holds many sectors)
  one <- function(s, d, b, cat, sub, ech) {
    g$value[g$sector == s & g$effective_date == d & g$pay_basis == b & g$category == cat &
              (g$subcategory %in% sub) & g$echelon %in% ech]
  }
  expect_equal(one("printing_paper", "1998-05-01", "hourly", "I", "1", c("1", "2", "15")), c(1.030, 0.917, 0.986))
  expect_equal(one("printing_paper", "1998-05-01", "hourly", "I", "3", c("1", "2", "15")), c(1.141, 1.145, 1.305))
  expect_equal(one("press", "2000-05-01", "hourly", "2", "22", "8"), 1.932)
  expect_true(all(c("drug_wholesale", "private_clinics") %in% g$sector))
  start <- tapply(g$effective_date, g$sector, min)
  expect_gte(sum(start < "1997-01-01"), 48L)
  expect_gte(sum(start < "1994-01-01"), 40L)
  # agreements of 1989-1991, read in the French whole issues
  expect_gte(sum(start < "1991-01-01"), 45L)
  o <- g[g$jort_date >= "1989-01-01" & g$jort_date < "1992-01-01" & g$read_from == "ocr", ]
  expect_equal(length(unique(paste(o$sector, o$avenant, o$jort_date))), 81L)
  expect_equal(unique(o$supplement_1981), "excluded")
  expect_equal(one("vehicle_rental", "1991-05-01", "monthly", "17", NA, c("1", "16")), c(428.862, 717.475))
  expect_equal(one("press", "1989-01-01", "hourly", "7", "73", c("1", "14")), c(1.214, 1.711))
  # printed 147301 for 117301: kept and flagged
  fc <- g[g$sector == "food_canning" & g$effective_date == "1988-06-01" & g$pay_basis == "monthly" & g$category == "2", ]
  expect_equal(fc$value[fc$flag %in% "misprint_confirmed"], 147.301)
  # conventions of 1974-1977 and agreements of 1983-1987, read in the French whole issues
  expect_equal(sum(start < "1978-01-01"), 36L)
  expect_equal(sum(start < "1988-01-01"), 44L)
  early <- g[g$effective_date < "1981-01-01", ]
  expect_true(all(is.na(early$supplement_1981)))
  expect_true(all(early$read_from == "image"))
  row1 <- function(sector, date, basis) {
    x <- g[g$sector == sector & g$effective_date == date & g$pay_basis == basis, ]
    x$value[x$row_order == 1L]
  }
  expect_equal(range(row1("metal_construction", "1974-05-01", "hourly"), na.rm = TRUE), c(0.130, 0.195))
  # fractions of a millime, as printed
  expect_equal(row1("leather", "1974-06-01", "hourly")[1:3], c(0.130, 0.1326, 0.1352))
  expect_equal(row1("petroleum_distribution", "1983-01-01", "monthly")[1], 70.000)
  expect_equal(row1("insurance", "1975-01-01", "monthly")[1], 207.900)
  expect_equal(row1("hotels", "1983-01-01", "monthly")[1], 140.551)
  # half a millime, as printed
  expect_true(0.6575 %in% g$value[g$sector == "bakeries" & g$effective_date == "1990-10-01"])
  # agreements of 1993-1994, read in the French whole issues
  expect_equal(one("leather", "1994-05-01", "monthly", "1", NA, c("1", "29")), c(150.095, 171.964))
  expect_equal(one("soft_drinks", "1993-05-01", "hourly", "5", NA, c("1", "13")), c(0.985, 1.101))
  expect_equal(one("wholesale_retail_trade", "1995-05-01", "monthly", "17", "أ", "13"), 372.793)
  expect_equal(unique(g$supplement_1981[g$pdf_file == "fr_1993_070.pdf" & g$sector == "knitwear_clothing"]), "excluded")
  expect_false(any(g$sector == "vehicle_rental" & g$effective_date == "1995-05-01"))
  # tables of 1999-2025 added in the second round
  expect_equal(one("private_clinics", "2003-05-01", "monthly", "تنفيذ", "1", "1"), 213.200)
  expect_equal(one("flour_mills", "2014-05-01", "hourly", "V", NA, c("0", "13")), c(3.229, 3.403))
  expect_equal(one("private_education", "2005-07-01", "monthly", "أستاذ مدرسة ابتدائية رتبة أولى", NA, c("1", "16")), c(469.192, 578.662))
  expect_equal(max(g$effective_date[g$sector == "drug_wholesale"]), "2010-05-01")
  # fuel stations 2005: the official correction, not the first printing with columns out of order
  mf <- g[g$sector == "mechanics_fuel_stations" & g$effective_date == "2005-05-01", ]
  expect_false(any(mf$flag %in% "misprint_confirmed"))
  # earlier agreements for every sector but three
  first <- tapply(g$effective_date, g$sector, function(d) length(unique(d)))
  hist <- unique(g$sector[g$pdf_file %in% g$pdf_file[g$read_from == "ocr"]])
  expect_gte(length(hist), 40L)
  expect_true(all(first[setdiff(hist, "private_clinics")] > 1L))
})

test_that("allowances are well formed and match the printed JORT values", {
  al <- load_wages("allowances")
  expect_true(all(al$sector %in% load_wages("sectors")$sector))
  expect_true(all(al$value > 0))
  expect_true(all(grepl("^\\d{4}-\\d{2}-\\d{2}$", al$effective_date)))
  expect_false(any(duplicated(al[, c("sector", "pdf_file", "allowance", "article", "effective_date", "staff_group", "regime_hours", "unit")])))
  ag <- load_wages("agreements")
  expect_equal(sum(ag$n_allowance_amounts, na.rm = TRUE), nrow(al))
  # every agreement was read for its allowances; those that print none have 0
  # (one pdf can hold two avenants of a sector, so the key includes the avenant)
  key <- function(d) paste(d$sector, d$pdf_file, d$avenant)
  expect_false(anyNA(ag$n_allowance_amounts))
  expect_false(any(duplicated(key(ag))))
  expect_setequal(key(ag[ag$n_allowance_amounts > 0, ]), key(al))
  n <- table(key(al))
  expect_equal(as.integer(n[key(ag[ag$n_allowance_amounts > 0, ])]), as.integer(ag$n_allowance_amounts[ag$n_allowance_amounts > 0]))
  v <- function(s, type, date, group = "all") {
    al$value[al$sector == s & al$allowance == type & al$effective_date == date & al$staff_group == group]
  }
  expect_equal(v("textile", "transport", "1974-06-01"), 2)
  expect_equal(v("textile", "transport", "2026-01-01", "cadres"), 87.165)
  # from 2016 the textile allowance includes the 5 dinars of decree 82-503: 1.06 x (39 + 5)
  expect_equal(v("textile", "transport", "2015-09-01"), 39)
  expect_equal(v("textile", "transport", "2016-08-01", "execution, maitrise"), 46.64)
  expect_equal(v("textile", "transport", "2020-01-01", "cadres"), 63.027)
  expect_equal(v("construction", "transport", "2014-05-01"), 48.5)
  expect_equal(v("banks", "transport", "2012-05-01", "directeur"), 130)
  expect_equal(v("cafes_restaurants", "transport", "2009-07-01", "categories 4-6"), 13.9)
  # the 1991 allowance of the lowest bank grades, inside the grid from May 1996 (see the grids' test)
  b <- al[al$sector == "banks" & al$allowance == "complementary_increase" & al$staff_group == "agent de service, huissier", ]
  expect_equal(sum(b$value), 57)
  # 1974-1977: transport was 2 dinars a month in every convention but that of the banks
  tr <- al[al$allowance == "transport" & al$unit == "TND/month" & al$jort_date < "1978-01-01" & al$sector != "banks", ]
  expect_gt(length(unique(tr$sector)), 30L)
  expect_true(all(tr$value == 2))
  expect_equal(v("dairy", "transport", "1983-01-01"), 3.5)
  expect_equal(v("flour_mills", "basket", "1983-01-01"), 0.25)
  expect_equal(v("alcoholic_beverages", "transport", "1983-01-01", "senior cadres"), 8.667)
  expect_equal(v("salt_works", "dust", "1975-06-01", "dryer operator"), 0.0067)
  expect_equal(v("foundry_mechanical", "death", "1975-01-01"), 30)
  # an agreement with allowances and no wage grid
  expect_equal(v("wood_furniture", "transport", "1976-05-01"), 2)
  # agreements between 1988 and the latest one
  expect_equal(v("hotels", "transport", "2003-05-01"), 15)
  expect_equal(v("hotels", "transport", "1999-05-01"), 11.5)
  expect_equal(v("paint", "travel", "2004-05-01", "overnight"), 8)
  expect_equal(v("private_education", "pedagogical", "2004-07-01", "application teacher"), 43)
  expect_equal(v("private_education", "transport", "2005-07-01", "bursar, third grade"), 39.5)
  # one pdf, two avenants
  pc <- al[al$pdf_file == "ar-2015-0007.pdf" & al$sector == "private_clinics", ]
  expect_equal(pc$avenant, rep(c("5", "6"), each = 3))
  # private education: the parts add up to the totals printed beside them
  p <- al[al$sector == "private_education" & al$jort_date == "1987-08-21" & al$unit == "TND/month", ]
  tot <- function(group, date) sum(p$value[p$staff_group == group & p$effective_date == date])
  expect_equal(sapply(paste("primary, category", 1:4), tot, "1985-01-01", USE.NAMES = FALSE), c(90, 85, 82, 80))
  expect_equal(sapply(paste("primary, category", 1:4), tot, "1986-01-01", USE.NAMES = FALSE), c(104, 97, 93, 90))
  expect_equal(tot("secondary, principal teacher", "1985-01-01"), 156)
  expect_equal(tot("nursery, carer, first grade", "1985-01-01"), 85)
})

test_that("wage_panel follows jobs by year and agrees with the grids", {
  p <- load_wages("wage_panel")
  expect_false(anyDuplicated(p[c("job_id", "year")]) > 0)
  expect_true(all(p$status %in% c("new", "carried", "decreed", "gap")))
  expect_true(all(is.na(p$wage_entry[p$status == "gap"])))
  expect_true(all(!is.na(p$gap_reason) == (p$status == "gap")))
  # legal wages never fall from one year to the next
  p <- p[order(p$job_id, p$year), ]
  d <- diff(p$wage_entry_december)
  same <- p$job_id[-1] == p$job_id[-nrow(p)]
  expect_true(all(d[same] >= 0, na.rm = TRUE))
  # the lowest textile grade earned the minimum wage from 1974 to 1985
  x <- p[p$job_id == "textile_001" & p$year <= 1985, ]
  expect_equal(x$year, 1974:1985)
  expect_true(all(abs(x$entry_to_smig - 1) < 0.001))
  # printed January 1983 wage (0.311) and supplement (0.146), 208 hours
  expect_equal(x$wage_entry[x$year == 1983], (0.311 + 0.146) * 208, tolerance = 1e-6)
  # hourly grid of 2025 (3.035 at entry)
  x <- p[p$job_id == "textile_001" & p$year == 2025, ]
  expect_equal(x$wage_entry_december, 3.035 * 208, tolerance = 1e-6)
  r <- load_wages("yearly_reference")
  expect_equal(r$cpi_2025[r$year == 2025], 100)
  expect_true(all(diff(r$smig_month_48h) >= 0) && all(diff(r$cpi_2025) > 0))
  expect_equal(p$real_entry, p$wage_entry * 100 / r$cpi_2025[match(p$year, r$year)], tolerance = 1e-4)
})

test_that("minimum wages since 1974 match the decrees", {
  m <- load_wages("minimum_wages")
  v <- function(date, basis, h) m$value[m$measure == "smig" & m$effective_date == date & m$pay_basis == basis & m$regime_hours == h]
  expect_equal(v("1974-01-01", "hourly", "48"), 0.130)
  expect_equal(v("1990-01-01", "monthly", "48"), 120.016)
  expect_equal(v("2016-08-01", "monthly", "40"), 305.586)
  expect_equal(v("2025-01-01", "monthly", "48"), 528.320)
})

test_that("early_wages holds the printed amounts and keeps their rate base apart", {
  e <- load_wages("early_wages")
  expect_false(anyNA(e$value)); expect_true(all(e$value > 0))
  expect_false(anyNA(e[, c("series", "sector", "measure", "unit", "instrument", "instrument_date", "jort_no", "jort_page", "pdf_file")]))
  expect_true(all(grepl("^\\d{4}-\\d{2}-\\d{2}$", e$jort_date)))
  # an order is never printed before it is signed
  expect_true(all(e$jort_date >= e$instrument_date))
  r <- e[e$series == "wage_regulation", ]
  expect_true(all(r$rate_base %in% c("1944", "current", "not stated")))
  expect_true(all(!is.na(r$job_fr)))
  k <- c("series", "sector", "region", "job", "staff_group", "measure", "pay_basis", "effective_date", "jort_date", "note")
  expect_false(any(duplicated(e[, k])))
  # farm floor, francs of 1956 to millimes of 1971
  m <- e[e$series == "minimum_wage" & e$sector == "agriculture", ]
  expect_equal(max(m$value[m$jort_date == "1956-05-01"]), 0.350)
  expect_equal(m$value[m$jort_date == "1971-05-04"], 0.600)
  # shoe factories 1959: a skilled worker, both zones
  s <- r[r$sector == "shoe factories and shoe repair" & r$job == "skilled worker", ]
  expect_equal(s$value[order(s$region)], c(1.219, 1.164))
  # salt works 1960: the welder's rate as corrected in a later issue
  expect_equal(r$value[r$sector == "salt works" & r$job == "mechanic-welder"], 0.1126)
  # practical-work instructors and substitute teachers
  expect_equal(sort(e$value[e$sector == "University of Tunis"]), c(10, 10, 20, 30))
  expect_equal(max(e$value[e$sector == "public primary schools"]), 2.133)
  # state manual workers 1973: lowest and highest pay
  p <- e[grepl("^manual workers of the state", e$sector), ]
  expect_equal(nrow(p), 120L); expect_equal(range(p$value), c(25, 116.25))
  # zone II is never paid more than zone I
  z <- merge(r[r$region == "zone I", ], r[r$region == "zone II", ], by = c("sector", "job", "pay_basis", "jort_date"))
  expect_true(nrow(z) > 50L && all(z$value.y <= z$value.x))
})

test_that("pay and productivity tables are consistent", {
  skip_if_not_installed("arrow")
  p <- load_wages("pay_productivity")
  expect_equal(p$year, 1991:2025)
  a <- p[!is.na(p$compensation_mTND), ]
  expect_equal(a$year, 2001:2025)
  expect_equal(a$labour_share_pct, a$compensation_mTND / a$value_added_mTND * 100, tolerance = 1e-4)
  expect_true(all(a$value_added_mTND < a$gdp_mTND))
  # accounts of 2023, as printed
  expect_equal(p$compensation_mTND[p$year == 2023], 66060.3)
  s <- load_wages("sector_productivity")
  expect_equal(nrow(s), 13L * 11L)
  expect_false(any(duplicated(s[, c("sector", "year")])))
  expect_true(all(s$labour_share_pct > 10 & s$labour_share_pct < 75))
  expect_setequal(unique(s$year[!is.na(s$employed_thousand)]), c(2019, 2022, 2023))
  # sectors are part of the whole economy
  tot <- tapply(s$compensation_mTND, s$year, sum)
  expect_true(all(tot < p$compensation_mTND[match(names(tot), p$year)]))
  # 2018: values printed on the wrong line are put back
  expect_equal(s$compensation_mTND[s$sector == "mechanical_electrical" & s$year == 2018], 2189.4)
})
