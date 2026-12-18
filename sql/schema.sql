Create database attendance_db;
use attendance_db;
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100)
);

CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    record_date Date,
    check_in DATETIME ,
    check_out DATETIME,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
    on delete cascade
);

select * from employees;
select * from attendance;