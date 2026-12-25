create schema pipeline ;

CREATE TABLE pipeline.pipeline_audit (
    batch_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source_file TEXT NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'RUNNING'
        CHECK (status IN ('RUNNING', 'SUCCESS', 'FAILED')),

    started_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ended_at TIMESTAMPTZ,

    records_read INTEGER NOT NULL DEFAULT 0
        CHECK (records_read >= 0),

    records_loaded INTEGER NOT NULL DEFAULT 0
        CHECK (records_loaded >= 0),

    records_rejected INTEGER NOT NULL DEFAULT 0
        CHECK (records_rejected >= 0),

    error_message TEXT,

    CHECK (ended_at IS NULL OR ended_at >= started_at)
);

CREATE TABLE pipeline.rejected_records (
    reject_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    batch_id BIGINT NOT NULL,

    source_row_number INTEGER NOT NULL
        CHECK (source_row_number > 0),

    record_data JSONB NOT NULL,
    rejection_reason TEXT NOT NULL,

    rejected_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_rejected_batch
        FOREIGN KEY (batch_id)
        REFERENCES pipeline.pipeline_audit(batch_id)
);

CREATE SCHEMA IF NOT EXISTS staging ;
----------------------------------------------------------
----------------create staging.order_ingest---------------
----------------------------------------------------------
CREATE TABLE staging.orders_ingest (
    staging_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    batch_id BIGINT NOT NULL
        REFERENCES pipeline.pipeline_audit(batch_id),

    source_row_number INTEGER NOT NULL
        CHECK (source_row_number > 0),

    order_id TEXT,
    customer_id TEXT,
    order_status TEXT,

    order_purchase_timestamp TEXT,
    order_approved_at TEXT,
    order_delivered_carrier_date TEXT,
    order_delivered_customer_date TEXT,
    order_estimated_delivery_date TEXT,

    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT unique_batch_source_row
        UNIQUE (batch_id, source_row_number)
);

---------------------------------------------------------------
----------------------create public.order table----------------
---------------------------------------------------------------
CREATE TABLE public.orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    order_status TEXT NOT NULL,

    order_purchase_timestamp TIMESTAMP,
    order_approved_at TIMESTAMP,
    order_delivered_carrier_date TIMESTAMP,
    order_delivered_customer_date TIMESTAMP,
    order_estimated_delivery_date TIMESTAMP,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP)
);

---------------------------------------------------------
------------------verifying tables ----------------------
---------------------------------------------------------

SELECT table_schema , table_name
FROM information_schema.tables
WHERE table_schema IN ('pipeline', 'staging', 'public')
AND table_name IN (
	'pipeline_audit',
	'rejected_records',
	'orders_ingest',
	'orders'
)
ORDER BY table_schema, table_name ;


