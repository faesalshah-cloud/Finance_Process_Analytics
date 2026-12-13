SELECT *, order_value-shipped_value AS unfulfilled, shipped_value-billed_value AS unbilled, billed_value-collected_value AS receivable, bill_day-ship_day AS billing_delay FROM source;
