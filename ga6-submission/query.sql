WITH lit_quartiles AS (
    SELECT 
        d.dist_id,
        d.pc11_pca_tot_p,
        CAST(d.pc11_pca_lit_p AS FLOAT) / NULLIF(d.pc11_pca_tot_p, 0) as literacy_rate,
        NTILE(4) OVER (ORDER BY CAST(d.pc11_pca_lit_p AS FLOAT) / NULLIF(d.pc11_pca_tot_p, 0)) as lit_quartile
    FROM districts d
    WHERE d.pc11_pca_tot_p > 0 AND d.pc11_pca_lit_p IS NOT NULL
),
pollution_2020 AS (
    SELECT dist_id, pm25
    FROM pollution
    WHERE year = 2020
)
SELECT 
    l.lit_quartile,
    COUNT(l.dist_id) as district_count,
    ROUND(AVG(p.pm25), 2) as avg_pm25_2020
FROM lit_quartiles l
JOIN pollution_2020 p ON l.dist_id = p.dist_id
GROUP BY l.lit_quartile
ORDER BY l.lit_quartile;
