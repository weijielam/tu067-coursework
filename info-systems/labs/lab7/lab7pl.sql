-- QUESTION 3
DECLARE
    v_last_name VARCHAR2(20) := 'Smith';
    v_current_credits NUMBER(3);
BEGIN
    SELECT current_credits
    INTO v_current_credits
    FROM students
    WHERE last_name = v_last_name;
    IF v_current_credits IS NULL THEN
        DBMS_OUTPUT.PUT_LINE('Student ' || v_last_name || ' Does not Exist');
    ELSIF v_current_credits > 0 AND v_current_credits < 5 THEN
        DBMS_OUTPUT.PUT_LINE('Not Enough Credits');
    ELSIF v_current_credits > 5 AND v_current_credits < 10 THEN
        DBMS_OUTPUT.PUT_LINE('Credits need to be improved');
    ELSIF v_current_credits > 10 AND v_current_credits < 15 THEN
        DBMS_OUTPUT.PUT_LINE('Credits Completed');
    ELSE
        DBMS_OUTPUT.PUT_LINE('Student has an unusual credit value');
    END IF;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            DBMS_OUTPUT.PUT_LINE('Student ' || v_last_name || ' Does not exist');
END;

-- QUESTION 4
DECLARE
    v_student students%rowtype;
    v_first_name VARCHAR2(20) := 'Patrick';
    v_last_name VARCHAR2(20) := 'Poll';
BEGIN
    SELECT * 
    INTO v_student 
    FROM students 
    WHERE first_name = v_first_name AND last_name = v_last_name;

    DBMS_OUTPUT.PUT_LINE('Student Info ');
    DBMS_OUTPUT.PUT_LINE('ID: '|| v_student.id );
    DBMS_OUTPUT.PUT_LINE('Name: '|| v_student.first_name ||' '|| v_student.last_name);
    DBMS_OUTPUT.PUT_LINE('Major: '|| v_student.major );
    DBMS_OUTPUT.PUT_LINE('Current Credits: '|| v_student.current_credits );
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            DBMS_OUTPUT.PUT_LINE('Student ' || v_first_name ||' '|| v_last_name || ' Does not exist');
END;

-- QUESTION 5
DECLARE
    v_Radius NUMBER := 2;
BEGIN
    LOOP
        DBMS_OUTPUT.PUT_LINE('The AREA of the circle is ' || v_RADIUS*v_RADIUS);
        v_Radius := v_Radius + 1;
        EXIT WHEN v_Radius > 10;
    END LOOP;
END;