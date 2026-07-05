SELECT COUNT(*) AS total_records
FROM
`glassy-mystery-501407-j8.telecom_dw.api_users`;

-- sample data check
SELECT *
FROM
`glassy-mystery-501407-j8.telecom_dw.api_users`
LIMIT 10;

-- recharge validation after oracle
SELECT COUNT(*) AS total_recharge_records
FROM
`glassy-mystery-501407-j8.telecom_dw.api_users`;

SELECT *
FROM
`glassy-mystery-501407-j8.telecom_dw.api_users`
LIMIT 10;


select count(*) as failed_records
from
`glassy-mystery-501407-j8.telecom_dw.telecom_recharge`
where status = 'FAILED';

CREATE OR REPLACE TABLE
`glassy-mystery-501407-j8.telecom_dw.telecom_recharge`
AS
SELECT
  subscriber_id,
  recharge_amount,
  circle,
  status,
  load_date
FROM `glassy-mystery-501407-j8.telecom_dw.telecom_recharge_ext`;



