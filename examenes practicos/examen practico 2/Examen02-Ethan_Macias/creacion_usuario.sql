create role Antonio with login inherit password '1234';
grant all privileges on database esportsleague to Antonio;
grant all privileges on schema public to Antonio;
grant all privileges on all tables in schema public to Antonio;
grant all privileges on all sequences in schema public to Antonio;