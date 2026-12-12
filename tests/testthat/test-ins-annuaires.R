test_that("ins_demographics_annual covers 1995-2023 with valid vital statistics", {
  data("ins_demographics_annual", package = "tncensus")
  d <- ins_demographics_annual
  expect_equal(nrow(d), 29L)
  expect_equal(ncol(d), 21L)
  expect_equal(d$year, 1995L:2023L)

  expect_false(anyNA(d$population_thousands))
  expect_false(anyNA(d$births))
  expect_false(anyNA(d$infant_mortality_rate))
  expect_equal(d$infant_mortality_rate[d$year == 2002L], 22.1)
  expect_true(all(d$population_thousands > 8500 & d$population_thousands < 12500))
  expect_true(all(diff(d$population_thousands) > 0))
  expect_true(all(d$tfr > 1.4 & d$tfr < 3.0))
  expect_true(all(d$life_expectancy_total > 70 & d$life_expectancy_total < 80))
})

test_that("ins_demographics_annual is internally consistent", {
  data("ins_demographics_annual", package = "tncensus")
  d <- ins_demographics_annual
  # male + female = total (thousands, rounding tolerance)
  expect_true(all(abs(d$pop_male_thousands + d$pop_female_thousands - d$population_thousands) <= 0.2))
  # crude birth rate = births / population
  expect_true(all(abs(d$births / d$population_thousands - d$crude_birth_rate) <= 0.15))
  # natural increase (%) = (CBR - CDR) / 10
  expect_true(all(abs((d$crude_birth_rate - d$crude_death_rate) / 10 - d$natural_increase_pct) <= 0.02))
  # stillbirth rate = stillbirths / births * 1000
  expect_true(all(abs(d$stillbirths / d$births * 1000 - d$stillbirth_rate) <= 0.15))
  # nuptiality rate = 2 * marriages / population (1995-2020; 2021 revised denominator)
  d_pre21 <- d[d$year <= 2020L, ]
  expect_true(all(abs(2 * d_pre21$marriages / d_pre21$population_thousands - d_pre21$nuptiality_rate) <= 0.15))
  # regression guard: fused Arabic/digit tokens once truncated these to 3 digits
  expect_equal(d$marriages[d$year == 2000], 63902)
  expect_equal(d$stillbirths[d$year == 2000], 1641)
  expect_equal(d$life_expectancy_total[d$year == 1999], 72.5)
})

test_that("ins_demographics_editions keeps every vintage", {
  data("ins_demographics_editions", package = "tncensus")
  e <- ins_demographics_editions
  expect_equal(length(unique(e$edition)), 22L)
  expect_equal(sum(e$metric == "births"), 112L)
  expect_equal(sum(e$metric == "population_thousands"), 112L)
  expect_equal(sum(e$metric == "marriages"), 112L)
  expect_equal(sum(e$metric == "infant_mortality_rate"), 112L)
  expect_false(anyDuplicated(e[, c("metric", "year", "edition")]) > 0)
  # documented revision: 2017 TFR revised from 2.21 to 2.29
  tfr17 <- e$value[e$metric == "tfr" & e$year == 2017]
  expect_true(all(c(2.21, 2.29) %in% tfr17))
})

test_that("ins_governorate_annual covers 24 governorates across 1994-2023", {
  data("ins_governorate_annual", package = "tncensus")
  data("ins_demographics_annual", package = "tncensus")
  g <- ins_governorate_annual

  expect_equal(nrow(g), 714L)
  expect_equal(ncol(g), 13L)
  expect_equal(range(g$year), c(1994L, 2023L))
  expect_equal(length(unique(g$governorate_code)), 24L)
  expect_false(anyDuplicated(g[, c("governorate_code", "year")]) > 0)
  expect_false(anyNA(g$governorate_name))
  expect_false(anyNA(g$governorate_name_ar))
  expect_false(anyNA(g$region_name))

  # 24 governorates for 2001-2023 population
  pop_counts <- table(g$year[!is.na(g$population_thousands)])
  expect_equal(length(pop_counts), 23L)
  expect_true(all(pop_counts == 24L))

  # 24 governorates for 2000-2023 births and deaths; 23 for 1997-1999 (pre-Manouba)
  bir_counts <- table(g$year[!is.na(g$births_thousands)])
  expect_true(all(bir_counts[as.character(1997:1999)] == 23L))
  expect_true(all(bir_counts[as.character(2000:2023)] == 24L))
})

test_that("ins_governorate_annual sums match national totals and internal rates", {
  data("ins_governorate_annual", package = "tncensus")
  data("ins_demographics_annual", package = "tncensus")
  g <- ins_governorate_annual
  nat <- ins_demographics_annual

  # Population sums match national 2003-2021 within +/- 0.5 thousand
  pop_sum <- aggregate(population_thousands ~ year, data = g, FUN = sum)
  m_pop <- merge(pop_sum, nat[, c("year", "population_thousands")], by = "year", suffixes = c("_gov", "_nat"))
  m_pop03 <- m_pop[m_pop$year >= 2003L, ]
  expect_true(all(abs(m_pop03$population_thousands_gov - m_pop03$population_thousands_nat) <= 0.5))

  # Marriage sums match national within +/- 2 across all 1995-2021
  mar_sum <- aggregate(marriages ~ year, data = g, FUN = sum)
  m_mar <- merge(mar_sum, nat[, c("year", "marriages")], by = "year", suffixes = c("_gov", "_nat"))
  expect_true(all(abs(m_mar$marriages_gov - m_mar$marriages_nat) <= 2))

  # Birth sums match national within +/- 350 births (rounding of 24 governorates at 0.1k)
  bir_sum <- aggregate(births_thousands ~ year, data = g, FUN = sum)
  m_bir <- merge(bir_sum, nat[, c("year", "births")], by = "year")
  expect_true(all(abs(m_bir$births_thousands * 1000 - m_bir$births) <= 350))

  # Internal CDR identity: deaths / population * 1000 ~= crude_death_rate (within 1.2/1000 for all 552 cells)
  sub <- g[!is.na(g$population_thousands) & !is.na(g$deaths_thousands) & !is.na(g$crude_death_rate), ]
  expect_equal(nrow(sub), 552L)
  expect_true(all(abs(sub$deaths_thousands / sub$population_thousands * 1000 - sub$crude_death_rate) <= 1.2))
  expect_true(median(abs(sub$deaths_thousands / sub$population_thousands * 1000 - sub$crude_death_rate)) <= 0.1)

  # COVID-19 mortality spike in 2021 vs 2019 across Tunis
  tunis19 <- g$crude_death_rate[g$governorate_code == 11L & g$year == 2019L]
  tunis21 <- g$crude_death_rate[g$governorate_code == 11L & g$year == 2021L]
  expect_equal(tunis19, 6.8)
  expect_equal(tunis21, 9.6)
})

test_that("full 21-chapter INS Annuaire Parquet corpus loads and passes spot checks", {
  skip_if_not_installed("arrow")

  chs <- ins_annuaire_chapters()
  expect_equal(nrow(chs), 21L)
  expect_true(all(c(
    "population", "education_culture", "youth_sport", "health", "justice",
    "employment_wages", "agriculture", "energy", "industry", "tourism",
    "transport", "communications", "domestic_trade", "foreign_trade",
    "money_banking", "state_budget", "national_accounts", "climatology",
    "environment", "enterprises", "annex"
  ) %in% chs$chapter))
  expect_true(sum(chs$n_cells) > 580000)
  expect_true(all(chs$edition_max >= 2023L))

  # Catalog search and filtering
  cat_ag21 <- ins_annuaire_tables(chapter = "agriculture", edition = 2021L)
  expect_true(nrow(cat_ag21) >= 14L)
  expect_true(all(cat_ag21$chapter == "agriculture"))
  expect_true(all(cat_ag21$edition == 2021L))

  cat_srch <- ins_annuaire_tables(search = "c.r.ales")
  expect_true(nrow(cat_srch) >= 15L)

  # Spot-check Agriculture 7.1 (2021): cereals production total == sum of components
  ag71 <- load_ins_annuaire("agriculture", table_id = "7.1", edition = 2021L)
  expect_equal(nrow(ag71), 25L)
  ag20 <- ag71[ag71$year == 2020L, ]
  tot20 <- ag20$value[ag20$is_total]
  comp20 <- sum(ag20$value[!ag20$is_total])
  expect_equal(tot20, 1534.1)
  expect_equal(round(comp20, 1), 1534.1)

  # Spot-check National Accounts 17.1 (2021): space-separated thousands parsed cleanly
  na17 <- load_ins_annuaire("national_accounts", table_id = "17.1", edition = 2021L)
  dem21 <- na17$value[na17$row_label == "Demande Int\u00e9rieure" & na17$year == 2021L]
  expect_equal(dem21, 143644.5)

  # Spot-check Climatology 18.1 (2021): negative temperatures preserved
  cl18 <- load_ins_annuaire("climatology", table_id = "18.1", edition = 2021L)
  biz21 <- cl18$value[cl18$row_label == "Bizerte" & cl18$year == 2021L]
  expect_equal(biz21, -0.3)

  # latest_only deduplication works across overlapping editions
  en_all <- load_ins_annuaire("energy", table_id = "8.1", edition = 2019:2021)
  en_lat <- load_ins_annuaire("energy", table_id = "8.1", edition = 2019:2021, latest_only = TRUE)
  expect_true(nrow(en_lat) < nrow(en_all))
  expect_false(anyDuplicated(en_lat[, c("table_id", "row_label", "col_header")]) > 0)

  # Invalid chapter raises informative error
  expect_error(load_ins_annuaire("nonexistent_chapter"), "Unknown INS Annuaire chapter")
})
