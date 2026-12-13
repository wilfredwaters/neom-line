LOAD spatial; LOAD httpfs; SET s3_region='us-west-2';
COPY (SELECT id, sources[1].dataset ds, sources[1].record_id rid, ST_AsGeoJSON(geometry) g, CASE
  WHEN bbox.xmin BETWEEN 35.150 AND 35.205 AND bbox.ymin BETWEEN 28.055 AND 28.086 THEN 'khuraybah'
  WHEN bbox.xmin BETWEEN 35.228 AND 35.270 AND bbox.ymin BETWEEN 28.020 AND 28.050 THEN 'sharma'
  WHEN bbox.xmin BETWEEN 35.025 AND 35.055 AND bbox.ymin BETWEEN 28.140 AND 28.178 THEN 'gayal' END village
 FROM read_parquet('s3://overturemaps-us-west-2/release/2026-11-18.0/theme=buildings/type=building/*', hive_partitioning=1)
 WHERE bbox.xmin BETWEEN 35.02 AND 35.28 AND bbox.ymin BETWEEN 28.01 AND 28.18) TO 'vill.csv' (HEADER);
