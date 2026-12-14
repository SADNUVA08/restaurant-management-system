def validate_customer_id(customer_id):

    if not str(customer_id).strip():
        raise ValueError("Customer ID cannot be empty")

    if not str(customer_id).isdigit():
        raise ValueError("Customer ID must be a number")

    return int(customer_id)


def validate_customer(customer_name, email, phone):

    if not isinstance(customer_name, str) or not customer_name.strip():
        raise ValueError("Customer name cannot be empty")

    if len(customer_name.strip()) > 100:
        raise ValueError("Customer name is too long")

    if email is not None:
        if not isinstance(email, str):
            raise ValueError("Invalid email")

        email = email.strip()

        if len(email) > 100:
            raise ValueError("Email is too long")

    if phone is not None:
        if not isinstance(phone, str):
            raise ValueError("Invalid phone number")

        phone = phone.strip()

        if len(phone) > 20:
            raise ValueError("Phone number is too long")

    return customer_name.strip(), email, phone