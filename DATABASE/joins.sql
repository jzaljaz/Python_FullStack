-- create database shop
-- use shop;
-- create table product(pid int primary key,pname varchar(10),price int);
-- create table order_details(orderid int primary key,orderdate date,orderquantity int,pid int,foreign key(pid)references product(pid))
-- insert into product(pid,pname,price) values(01,"ProductA",2000),(02,"ProductB",1800)
-- insert into product(pid,pname,price) values(03,"ProductC",2500),(04,"ProductD",800);
-- insert into order_details(orderid,orderdate,orderquantity,pid) values(101,"2025-05-12",4,02),(102,"2026-06-24",5,01)
-- select * from product;
-- select * from order_details

-- select * from product left join order_details on product.pid=order_details.pid

select * from product cross join order_details
