SELECT 
  ROUND(AVG(p.pm25_1998), 2) AS mean_pm25_1998,
  ROUND(AVG(p.pm25_2020), 2) AS mean_pm25_2020,
  ROUND(((AVG(p.pm25_2020) - AVG(p.pm25_1998)) / AVG(p.pm25_1998)) * 100, 1) AS pct_increase
FROM districts d
JOIN pollution p ON d.id = p.id;
