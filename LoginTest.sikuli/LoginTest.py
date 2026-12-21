# Login Test

wait(2)

click("Images/EMAIL_FIELD.png")
type("test@example.com")

click("Images/PASSWORD_FIELD.png")
type("WrongPass123!")

click("LOGIN_BUTTON.png")

wait(3)

if exists("Images/ERROR_MESSAGE", 5):
    print("Login Test Passed!")
else:
    print("Login Test Failed!")