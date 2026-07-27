INSERT INTO tickets (id, title, description, department_id, category, priority, status)
VALUES
(1, 'Login problem', 'User cannot log into the internal dashboard', 1, 'IT', 'medium', 'open'),
(2, 'Pressure sensor issue', 'Pressure sensor gives unstable readings during operation', 2, 'Engineering', 'high', 'open'),
(3, 'Invoice mismatch', 'Invoice amount does not match purchase order', 3, 'Finance', 'medium', 'open'),
(4, 'Computer running slowly', 'Employee laptop is very slow after update', 1, 'IT', 'low', 'closed'),
(5, 'Pump vibration', 'Pump shows abnormal vibration during night shift', 2, 'Engineering', 'high', 'open'),
(6, 'Vacation request issue', 'Employee cannot submit vacation request in HR system', 4, 'HR', 'low', 'open'),
(7, 'Database connection failed', 'Application cannot connect to production database', 1, 'IT', 'high', 'open'),
(8, 'Maintenance required', 'Machine requires scheduled maintenance check', 5, 'Maintenance', 'medium', 'open'),
(9, 'Salary document missing', 'Employee cannot find salary document in portal', 4, 'HR', 'medium', 'closed'),
(10, 'Temperature alarm', 'Reactor temperature exceeded normal threshold', 2, 'Engineering', 'high', 'open');

