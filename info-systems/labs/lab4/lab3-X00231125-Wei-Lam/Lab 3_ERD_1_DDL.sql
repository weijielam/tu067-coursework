CREATE TABLE
    timecard (
        id number (10) GENERATED AS IDENTITY,
        employee_id number (10) NOT NULL,
        status_id number (10) NOT NULL,
        minutesWorked number (10) NOT NULL,
        date_submitted date NOT NULL,
        pay_period_id number (10) NOT NULL,
        PRIMARY KEY (id)
    );

CREATE TABLE
    employee (
        id number (10) GENERATED AS IDENTITY,
        last_name varchar2 (255) NOT NULL,
        first_name varchar2 (255) NOT NULL,
        role varchar2 (255) NOT NULL,
        PRIMARY KEY (id)
    );

CREATE TABLE
    timecard_status (
        id number (10) GENERATED AS IDENTITY,
        type varchar2 (255) NOT NULL,
        PRIMARY KEY (id)
    );

CREATE TABLE
    employee_address (
        id number (10) GENERATED AS IDENTITY,
        employeeId number (10) NOT NULL,
        line_1 varchar2 (255) NOT NULL,
        line_2 varchar2 (255),
        line_3 varchar2 (255),
        line_4 varchar2 (255),
        city varchar2 (255),
        region varchar2 (255),
        zip_or_postcode varchar2 (255),
        country varchar2 (255),
        PRIMARY KEY (id)
    );

CREATE TABLE
    payment_info (
        id number (10) GENERATED AS IDENTITY,
        employee_id number (10) NOT NULL,
        payment_method number (10) NOT NULL,
        payment_details varchar2 (255),
        PRIMARY KEY (id)
    );

CREATE TABLE
    payment_method_type (
        id number (10) GENERATED AS IDENTITY,
        type_name varchar2 (255) NOT NULL,
        PRIMARY KEY (id)
    );

CREATE TABLE
    employee_hierarchy (
        id number (10) GENERATED AS IDENTITY,
        employee_id number (10) NOT NULL UNIQUE,
        employee_manager_id number (10) NOT NULL,
        PRIMARY KEY (id)
    );

CREATE TABLE
    pay_period (
        id number (10) GENERATED AS IDENTITY,
        start_date date NOT NULL,
        end_date date NOT NULL,
        PRIMARY KEY (id)
    );

ALTER TABLE employee_address ADD CONSTRAINT FK_employee_address FOREIGN KEY (employeeId) REFERENCES employee (id);

ALTER TABLE payment_info ADD CONSTRAINT FK_payment_info FOREIGN KEY (employee_id) REFERENCES employee (id);

ALTER TABLE timecard ADD CONSTRAINT FK_timecard_01 FOREIGN KEY (status_id) REFERENCES timecard_status (id);

ALTER TABLE payment_info ADD CONSTRAINT FK_payment_info FOREIGN KEY (payment_method) REFERENCES payment_method_type (id);

ALTER TABLE timecard ADD CONSTRAINT FK_timecard_02 FOREIGN KEY (employee_id) REFERENCES employee (id);

ALTER TABLE timecard ADD CONSTRAINT FK_timecard_03 FOREIGN KEY (pay_period_id) REFERENCES pay_period (id);

ALTER TABLE employee_hierarchy ADD CONSTRAINT FK_employee_hierarchy_01 FOREIGN KEY (employee_id) REFERENCES employee (id);

ALTER TABLE employee_hierarchy ADD CONSTRAINT FK_employee_hierarchy_02 FOREIGN KEY (employee_manager_id) REFERENCES employee (id);