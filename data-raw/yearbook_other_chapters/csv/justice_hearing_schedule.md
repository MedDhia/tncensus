# Audiences régulières et foraines des justices de paix du ressort des tribunaux de Tunis et de Sousse

*Regular and itinerant hearings of the justices of the peace under the courts of Tunis and Sousse.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1921 (`bc6p06x1hnq`): p. 64, f43 (Tunis), p. 66, f44 (Sousse); sgt1922 (`bpt6k9105649x`): p. 64, f88 (Tunis), p. 66, f90 (Sousse); sgt1923 (`bpt6k9105649x`): p. 73, f571 (Tunis), p. 75, f573 (Sousse); sgt1924 (`bpt6k9105649x`): p. 71, f1061 (Tunis), p. 73, f1063 (Sousse); sgt1925 (`bpt6k9105650k`): p. 71, f95 (Tunis), p. 72, f96 (Sousse); sgt1926 (`bpt6k9105650k`): p. 81, f645 (Tunis), p. 82, f646 (Sousse); sgt1927 (`bpt6k91056510`): p. 83, f107 (Tunis), p. 84, f108 (Sousse); sgt1928 (`bpt6k91056510`): p. 79, f631 (Tunis), p. 80, f632 (Sousse); sgt1929 (`bpt6k9105652d`): p. 81, f109 (Tunis), p. 82, f110 (Sousse); sgt1930 (`bpt6k9105652d`): p. 85, f643 (Tunis), p. 86, f644 (Sousse); sgt1931 (`bc6p06z32h3`): p. 91, f95 (Tunis), p. 92, f96 (Sousse); sgt1932 (`bc6p06xpg03`): p. 91, f58 (Tunis), p. 92, f59 (Sousse); sgt1933 (`bc6p06xpt1j`): p. 61, f43 (Tunis), p. 62, f44 (Sousse); sgt1934 (`bc6p06xk6pp`): p. 57, f41 (Tunis), p. 58, f42 (Sousse); sgt1935 (`bpt6k9105653t`): p. 53, f73 (Tunis), p. 54, f74 (Sousse).

Transcriptions: `../transcribed/justice_<edition>.txt` (sections `@hearing_schedule`); rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 544. Editions: 15 (sgt1936 and sgt1939 print no hearing schedule).

Unit: `value` = number of hearings per `period` (week or month), derived from the printed text; the pages print no figures, only the calendar of sittings in words.

Printed once per edition (SPEC_ADDENDUM rule 5): every edition is kept, `year` = edition year. The schedules carry no date of their own; most entries are reprinted unchanged from edition to edition (changes listed below).

## Columns

- `census`: edition of the *Statistique générale de la Tunisie* (sgtYYYY).
- `table_id`: `hearing_schedule`.
- `gallica_ark`: Gallica ark of the volume.
- `source_page`: printed page number.
- `gallica_view`: Gallica view (fNNNN) of the page.
- `year`: edition year: the schedule is the one in force when the edition was compiled (no year is printed).
- `court`: court of first instance whose district (ressort) the justices of the peace belong to: Tunis or Sousse.
- `court_fr`: the same, as in the heading (Tribunal de Tunis / Tribunal de Sousse).
- `section_fr`: table heading as printed (letter and wording change between editions).
- `justice_of_peace`: justice of the peace (justice de paix), as printed.
- `hearing_kind`: `regular` (DATE DES AUDIENCES RÉGULIÈRES, at the seat of the justice of the peace; Sousse district only) or `itinerant` (audiences foraines, held in the localities listed).
- `locality`: locality of the itinerant hearing, as printed (empty for regular hearings and for "Pas d'audience foraine").
- `matter_fr`: kinds of hearing named in the clause (civile, commerciale, simple police, correctionnelle), as printed; empty for itinerant hearings (not stated).
- `periodicity_fr`: PÉRIODICITÉ column as printed (Tunis district only: Mensuelle, Bi-mensuelle, Tri-mensuelle).
- `schedule_fr`: day / date part of the printed text (JOURS D'AUDIENCE, or the date part of a regular-hearing clause), or "Pas d'audience foraine".
- `weekday`: weekday of the hearing (English), parsed from `schedule_fr`.
- `weekday_fr`: the same in French (singular).
- `weeks_of_month`: which weekdays of the month (`1;3`, `1;3;last` …) for hearings on given weekdays of the month; empty for weekly hearings.
- `frequency`: `weekly` ("Tous les …", "Chaque …"), `monthly`, `twice_monthly`, `thrice_monthly` (number of ordinal weekdays printed), `none` ("Pas d'audience foraine").
- `period`: `week` or `month`: the period `value` counts hearings in.
- `value`: number of hearings per `period` derived from the printed text (1 per week for "Tous les …"; the count of printed ordinals per month; 0 for "Pas d'audience foraine"); NA when no day is printed.
- `flag`: `not_applicable` when the clause prints no day or date (value NA); else empty.

## Layout and parsing

The Tunis-district table has four columns (JUSTICES DE PAIX; LOCALITÉS où sont tenues les audiences foraines; PÉRIODICITÉ; JOURS D'AUDIENCE) and lists only itinerant hearings. The Sousse-district table has DATE DES AUDIENCES RÉGULIÈRES (running text per justice of the peace) instead of PÉRIODICITÉ, and pairs the localities with the days line by line (e.g. "Monastir / Enfidaville" with "1er jeudi de chaque mois. / 3e vendredi de chaque mois."). Each regular-hearing text is split into its clauses (one per weekday and kind of hearing, e.g. Sfax: "Tous les mardis, audience civile. Tous les mercredis, audience commerciale. Audiences correctionnelle et simple police les 2e et 4e mercredis de chaque mois." = three rows); the day/date part goes to `schedule_fr`, the kinds of hearing to `matter_fr`, wording as printed (hyphenation at line ends removed, superscript ordinals typed 1er, 2e …). "Pas d'audience foraine" is one itinerant row with empty locality and value 0 (the JOURS D'AUDIENCE cell prints »).

Why `value` is derived: the package requires a numeric value and the pages hold none. The count of hearings per period is unambiguous in the printed text: "Tous les lundis" / "Chaque jeudi" = 1 per week; "1er, 3e et dernier samedis" = 3 per month; the Tunis PÉRIODICITÉ word (Mensuelle 1, Bi-mensuelle 2, Tri-mensuelle 3) is checked against the number of ordinal days printed. Weekly and monthly counts are kept apart through `period` (not converted). One clause prints no day: Thala, sgt1930 and sgt1935, "Audiences de simple police et correctionnelle." (value NA, flag `not_applicable`).

sgt1927 f108 prints its page number as "80" (the 0 is overprinted); the page sequence (f107 = 83, f109 = 85) gives 84, stored in `source_page`. "Tadjerouine." is printed with a stray full stop (dropped). sgt1930 and sgt1935 print "Tous les vendredis, audiences civile, commerciale." (Thala) and "audiences civile et commerciale, simple police correctionnelle" (Gafsa) as given.

## Changes between editions

- sgt1923 → sgt1924: Djerba regular audiences civile, commerciale, simple police et correctionnelle: Tous les mardis → Tous les jeudis; Kairouan regular audiences correctionnelle et simple police: Les 2e et 4e mercredis → Les 2e et 4e mardis; Mahdia regular audiences civile, commerciale, simple police et correctionnelle: le 2e vendredi de chaque mois → le 2e jeudi de chaque mois; Thala regular audiences de simple police et correctionnelle: Les 1er et 3e lundis de chaque mois → Les 1er et 3e samedis chaque mois
- sgt1925 → sgt1926: Le Kef itinerant Djerissa: 2e et 4e lundis → absent; Le Kef itinerant Ebba-Ksour: absent → 4e mardi; Le Kef itinerant Tadjerouine: absent → 3e lundi
- sgt1929 → sgt1930: Gabès itinerant: Pas d'audience foraine → absent; Gabès itinerant Médenine: absent → 2e vendredi; Gafsa itinerant Tozeur: 2e samedi de chaque mois → 2e et 4e samedi de chaque mois; Gafsa regular audiences civile et commerciale: Tous les mardis → absent; Gafsa regular audiences civile et commerciale, simple police correctionnelle: absent → Tous les mardis; Gafsa regular audiences correctionnelle et simple police: 1er et 3e mardis → absent; Kairouan regular audiences civile et commerciale: Tous les mercredis → absent; Kairouan regular audiences civile, commerciale, correctionnelle et simple police: absent → Tous les mardis; Kairouan regular audiences correctionnelle et simple police: Les 2e et 4e mardis → absent; Sousse itinerant Monastir: 1er jeudi de chaque mois → 2e mardi de chaque mois; Sousse regular audiences civile et commerciale: Tous les lundis → Tous les mercredis; Thala itinerant: Pas d'audience foraine → absent; Thala itinerant Kasserine: absent → 2e mardi; Thala regular audiences civile et commerciale: Tous les lundis → absent; Thala regular audiences civile, commerciale: absent → Tous les vendredis; Thala regular audiences de simple police et correctionnelle: Les 1er et 3e samedis chaque mois → (no day printed)
- sgt1930 → sgt1931: Gabès regular audiences simple police et correctionnelle: les 1er et 3e samedis de chaque mois → Les 1er et 3e samedis de chaque mois; Gafsa itinerant Tozeur: 2e et 4e samedi de chaque mois → 3e et 4e samedi de chaque mois; Gafsa regular audiences civile et commerciale, simple police correctionnelle: Tous les mardis → absent; Gafsa regular audiences civile, commerciale, simple police, correctionnelle: absent → Tous les mardis; Mahdia regular audiences civile, commerciale, simple police et correctionnelle: le 2e jeudi de chaque mois → Chaque jeudi; Sfax regular audiences correctionnelle et simple police: les 2e et 4e mercredis de chaque mois → Les 2e et 4e mercredis de chaque mois
- sgt1931 → sgt1932: Djerba regular Djerba: absent → Tous les jeudis, audiences civile, commerciale, simple police et correctionnelle; Djerba regular audiences civile, commerciale, simple police et correctionnelle: Tous les jeudis → absent; Gabès regular Gabès: absent → Tous les mercredis, audiences civile et commerciale. Audiences simple police et correctionnelle les 1er et 3e samedis de chaque mois; Gabès regular audiences civile et commerciale: Tous les mercredis → absent; Gabès regular audiences simple police et correctionnelle: Les 1er et 3e samedis de chaque mois → absent; Gafsa regular Gafsa: absent → Tous les mardis, audiences civile et commerciale, simple police correctionnelle; Gafsa regular audiences civile, commerciale, simple police, correctionnelle: Tous les mardis → absent; Kairouan itinerant: Pas d'audience foraine → absent; Kairouan regular Kairouan: absent → Tous les mardis, audiences civile, commerciale, correctionnelle et simple police; Kairouan regular audiences civile, commerciale, correctionnelle et simple police: Tous les mardis → absent; Mahdia itinerant: Pas d'audience foraine → absent; Mahdia regular Mahdia: absent → Chaque jeudi. Audiences civile, commerciale, simple police et correctionnelle; Mahdia regular audiences civile, commerciale, simple police et correctionnelle: Chaque jeudi → absent; Sfax itinerant: Pas d'audience foraine → absent; Sfax regular Sfax: absent → Tous les mardis, audience civile. Tous les mercredis, audience commerciale. Audiences correctionnelle et simple police les 2e et 4e mercredis de chaque mois; Sfax regular audience civile: Tous les mardis → absent; Sfax regular audience commerciale: Tous les mercredis → absent; Sfax regular audiences correctionnelle et simple police: Les 2e et 4e mercredis de chaque mois → absent; Sousse regular Sousse: absent → Tous les mercredis, audiences civile et commerciale — Le 1er mardi de chaque mois, audience de simple police; Sousse regular audience de simple police: Le 1er mardi de chaque mois → absent; Sousse regular audiences civile et commerciale: Tous les mercredis → absent; Thala regular Thala: absent → Tous les vendredis, audiences civile, commerciale. Audiences de simple police et correctionnelle; Thala regular audiences civile, commerciale: Tous les vendredis → absent; Thala regular audiences de simple police et correctionnelle: (no day printed) → absent
- sgt1933 → sgt1934: Le Kef itinerant Ebba-Ksour: 4e mardi → 2e et 4e mardis; Le Kef itinerant Mactar: 1er samedi → 1er lundi
- sgt1934 → sgt1935: Djerba regular Djerba: Tous les jeudis, audiences civile, commerciale, simple police et correctionnelle → absent; Djerba regular audiences civile, commerciale, simple police et correctionnelle: absent → Tous les jeudis; Gabès regular Gabès: Tous les mercredis, audiences civile et commerciale. Audiences simple police et correctionnelle les 1er et 3e samedis de chaque mois → absent; Gabès regular audiences civile et commerciale: absent → Tous les mercredis; Gabès regular audiences simple police et correctionnelle: absent → les 1er et 3e samedis de chaque mois; Gafsa regular Gafsa: Tous les mardis, audiences civile et commerciale, simple police correctionnelle → absent; Gafsa regular audiences civile et commerciale, simple police correctionnelle: absent → Tous les mardis; Kairouan itinerant: absent → Pas d'audience foraine; Kairouan regular Kairouan: Tous les mardis, audiences civile, commerciale, correctionnelle et simple police → absent; Kairouan regular audiences civile, commerciale, correctionnelle et simple police: absent → Tous les mardis; Mahdia itinerant: absent → Pas d'audience foraine; Mahdia regular Mahdia: Chaque jeudi. Audiences civile, commerciale, simple police et correctionnelle → absent; Mahdia regular audiences civile, commerciale, simple police et correctionnelle: absent → Chaque jeudi; Sfax itinerant: absent → Pas d'audience foraine; Sfax regular Sfax: Tous les mardis, audience civile. Tous les mercredis, audience commerciale. Audiences correctionnelle et simple police les 2e et 4e mercredis de chaque mois → absent; Sfax regular audience civile: absent → Tous les mardis; Sfax regular audience commerciale: absent → Tous les mercredis; Sfax regular audiences correctionnelle et simple police: absent → les 2e et 4e mercredis de chaque mois; Sousse regular Sousse: Tous les mercredis, audiences civile et commerciale — Le 1er mardi de chaque mois, audience de simple police → absent; Sousse regular audience de simple police: absent → Le 1er mardi de chaque mois; Sousse regular audiences civile et commerciale: absent → Tous les mercredis; Thala regular Thala: Tous les vendredis, audiences civile, commerciale. Audiences de simple police et correctionnelle → absent; Thala regular audiences civile, commerciale: absent → Tous les vendredis; Thala regular audiences de simple police et correctionnelle: absent → (no day printed)

## Validation

- Checks (PÉRIODICITÉ word against the number of days printed): 205; passed: 205; failed: 0.
- Every weekday and ordinal parsed (the build stops on any clause it cannot parse).
- Flagged rows: not_applicable: 12.
  - sgt1930 p.86 Thala regular audiences de simple police et correctionnelle = NA (not_applicable)
  - sgt1931 p.92 Thala regular audiences de simple police et correctionnelle = NA (not_applicable)
  - sgt1932 p.92 Sousse regular None = NA (not_applicable)
  - sgt1932 p.92 Sfax regular None = NA (not_applicable)
  - sgt1932 p.92 Gabès regular None = NA (not_applicable)
  - sgt1933 p.62 Sousse regular None = NA (not_applicable)
  - sgt1933 p.62 Sfax regular None = NA (not_applicable)
  - sgt1933 p.62 Gabès regular None = NA (not_applicable)
  - sgt1934 p.58 Sousse regular None = NA (not_applicable)
  - sgt1934 p.58 Sfax regular None = NA (not_applicable)
  - sgt1934 p.58 Gabès regular None = NA (not_applicable)
  - sgt1935 p.54 Thala regular audiences de simple police et correctionnelle = NA (not_applicable)

## Image versus OCR

- Every entry typed from the native-resolution page images (30 pages: sgt1921 f43 Tunis, sgt1921 f44 Sousse, sgt1922 f88 Tunis, sgt1922 f90 Sousse, sgt1923 f571 Tunis, sgt1923 f573 Sousse, sgt1924 f1061 Tunis, sgt1924 f1063 Sousse, sgt1925 f95 Tunis, sgt1925 f96 Sousse, sgt1926 f645 Tunis, sgt1926 f646 Sousse, sgt1927 f107 Tunis, sgt1927 f108 Sousse, sgt1928 f631 Tunis, sgt1928 f632 Sousse, sgt1929 f109 Tunis, sgt1929 f110 Sousse, sgt1930 f643 Tunis, sgt1930 f644 Sousse, sgt1931 f95 Tunis, sgt1931 f96 Sousse, sgt1932 f58 Tunis, sgt1932 f59 Sousse, sgt1933 f43 Tunis, sgt1933 f44 Sousse, sgt1934 f41 Tunis, sgt1934 f42 Sousse, sgt1935 f73 Tunis, sgt1935 f74 Sousse); the Gallica OCR was used only as a cross-check of place names.

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).
