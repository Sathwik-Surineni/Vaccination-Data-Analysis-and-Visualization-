SHOW TABLES;
SELECT COUNT(*) AS rows_coverage FROM coverage;
SELECT COUNT(*) AS rows_incidence FROM incidence;
SELECT COUNT(*) AS rows_cases FROM reported_cases;
SELECT COUNT(*) AS rows_intro FROM vaccine_introduction;
SELECT COUNT(*) AS rows_sched FROM vaccine_schedule;

SELECT * FROM coverage LIMIT 10;
SELECT * FROM incidence LIMIT 10;
