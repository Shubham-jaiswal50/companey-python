def run_all_checks():
    try:
        # --- Niche diye gaye kisi ek line ko uncomment karke test karein ---
        
        # 1. ZeroDivisionError
        # result = 10 / 0

        # 2. TypeError
        # result = "Age: " + 25

        # 3. ValueError
        # result = int("abc")

        # 4. IndexError
        # my_list = [1, 2, 3]; print(my_list[10])

        # 5. KeyError
        # my_dict = {"a": 1}; print(my_dict["b"])

        # 6. AttributeError
        # x = 5; x.append(2)

        # 7. NameError
        # print(undefined_variable)

        # 8. FileNotFoundError
        with open("fake_file.txt", "r") as f: content = f.read()

    except ZeroDivisionError:
        print("Error: Zero (0) se divide nahi kar sakte!")

    except TypeError:
        print("Error: Galat Data Type pass kiya hai!")

    except ValueError:
        print("Error: Value sahi format me nahi hai!")

    except IndexError:
        print("Error: List me ye index position exist nahi karti!")

    except KeyError:
        print("Error: Dictionary me ye key nahi mili!")

    except AttributeError:
        print("Error: Ye method is object par kaam nahi karta!")

    except NameError:
        print("Error: Ye variable kahi define nahi hai!")

    except FileNotFoundError:
        print("Error: Ye file system me nahi hai!")

    except Exception as e:
        # Baaki koi bhi dusra unexpected error aane par
        print(f"Koi anjaan error aaya: {e}")

# Run function
run_all_checks()