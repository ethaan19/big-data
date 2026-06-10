-- Step1: Find the total Sales Per Customer (Standalone CTE)
with total_sales as (
select customerid, sum(sales) as totalsales
from sales.orders
group by customerid
)
-- Step2: Find the last order date for each customer (Standalone CTE)
, last_order as (
select customerid, max(orderdate) as last_order
from sales.orders
group by customerid
)
-- Step3: Rank Customers based on Total Sales Per Customer (Nested CTE)
, customer_rank as (
select customerid, totalsales, rank() over (order by totalsales desc) as customerrank
from total_sales
)
-- Step4: segment customers based on their total sales (Nested CTE)
, customer_segments as (
select customerid, totalsales,
    case
        when totalsales > 100 then 'High'
        when totalsales > 80 then 'Medium'
        else 'Low'
    end as customersegments
from total_sales
)
-- Main Query
select sales.customers.customerid, sales.customers.firstname,
sales.customers.lastname, total_sales.totalsales, last_order.last_order,
customer_rank.customerrank, customer_segments.customersegments
from sales.customers left join total_sales on total_sales.customerid = sales.customers.customerid
left join last_order on last_order.customerid = sales.customers.customerid
left join customer_rank on customer_rank.customerid = sales.customers.customerid
left join customer_segments on customer_segments.customerid = sales.customers.customerid;

/* TASK 2:
   Generate a sequence of numbers from 1 to 20.
*/
with series as (
select 1 as mynumber
union all
select mynumber + 1
from series
where mynumber < 20
)
select * from series;

/* TASK 3:
   Generate a sequence of numbers from 1 to 1000.
*/
with series as (
select 1 as mynumber
union all
select mynumber + 1
from series
where mynumber < 1000
)
select * from series
option (maxrecursion 5000);
;

/* TASK 4:
   Build the employee hierarchy by displaying each employee's level within the organization.
   - Anchor Query: Select employees with no manager.
   - Recursive Query: Select subordinates and increment the level.
*/
with emp_hierarchy as (
select employeeid, firstname, managerid, 1 as level
from sales.employees
where managerid is null
union all
select e.employeeid, e.firstname, e.managerid, level + 1
from sales.employees as e inner join emp_hierarchy on e.managerid = emp_hierarchy.employeeid
)
select * from emp_hierarchy;