def input_error(func):

    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e)
        except IndexError:
            return "Enter the argument for the command"
        except KeyError as e:
            return f"Contact {str(e)} not found"
        except AttributeError as e:
            return f"Contact not found"

    return wrapper
