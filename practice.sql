DELETE FROM checks
WHERE website_id IN (SELECT id FROM websites WHERE name = 'Fake site');

DELETE FROM websites WHERE name = 'Fake site';

SELECT id, name FROM websites;