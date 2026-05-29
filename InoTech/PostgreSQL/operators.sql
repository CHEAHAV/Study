select * from products

-- < less than 
select * from products
where price < 20

-- > greater than
select * from products
where price > 20


-- equal to
select * from products
where product_name = 'Chang'

-- not equal to
select * from products 
where product_name <> 'Chang'

-- not equal to 
select * from products
where product_name != 'Chang'

-- like (it mean name like charactor that have to set)
select * from products
where product_name like 'C%'

-- Ilike (it mean you can search with lower charactor or upper charactor it all so to show the same)
select * from products
where product_name Ilike 'c%'

-- search the end of charactor
select * from products
where product_name Ilike '%s'

-- search with charactor that have
select * from products
where product_name Ilike '%S%'

-- or return all record that have product_name that have to set or price that have to set
select * from products
where product_name = 'Tarte au sucre' or price = 24.00

-- in return all record that column have in value column that store
select * from products
where price in (21.00, 30, 40, 50)

-- and return all record that column have in column that have to set
select * from products
where product_name = 'Tofu' and price = 23.25

-- between return all record that column have in value column between
select * from products
where price between 10 and 20

-- is null return all record that column is null
select * from products
where product_name is null

-- not return all record that column not have
select * from products
where product_name not Ilike ('%c%')

-- not in return all record that column not have in value column that store
select * from products
where price not in (21, 30, 40)

-- not between return all record that column not have in value column between
select * from products
where price not between 10 and 20

-- not null return all record that colum not have value null
select * from products
where price is not null