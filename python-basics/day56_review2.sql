select Name,CountryCode,Population from world.city where Population >8000000 order by Population desc limit 5;
select countrycode,count(name) from world.city group by CountryCode having count(name)>50 order by count(name) desc;
select CountryCode,count(*) ,sum(population) from world.city where CountryCode ='CHN';
select name,lifeexpectancy from world.country order by LifeExpectancy desc limit 5;
select count(name) from world.city where name like 'san%';
select CountryCode,count(name),avg(Population) from world.city group by CountryCode having count(name)>=100 order by avg(Population) desc limit 3;