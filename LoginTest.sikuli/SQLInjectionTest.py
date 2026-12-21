# SQL Injection Test

wait(2)

click("Images/EMAIL_FIELD.png")
type("' OR 1=1--'")

click("Images/PASSWORD_FIELD.png")
type("Wrong123")

click("Images/LOGIN_BUTTON.png")

wait(5)

print("SQL Injection Test Finished!")