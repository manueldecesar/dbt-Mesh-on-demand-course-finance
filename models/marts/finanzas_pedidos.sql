with orders as (
    select * from {{ ref('curso', 'fct_orders') }}
)

select
    *
from orders 