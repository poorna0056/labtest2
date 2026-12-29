select *, row_number() OVER(partition by departmenyt order by salary);
select *, rank() OVER(partition by departmenyt order by salary);
with omega(select * from employeee)
select * from omega;
