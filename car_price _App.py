from tkinter import *
import pickle

def format_value(value):
    if value >= 10000000:
        return f"{value/10000000:.2f} Cr"
    elif value >= 100000:
        return f"{value/100000:.2f} Lakhs"
    else:
        return str(value)

# Load Model
with open('./saved_models/RandomForestRegressor.pkl', 'rb') as f:
    model = pickle.load(f)

with open('./saved_scaling/scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

seller_selected_value = "Dealer"
fuel_selected_value = "Petrol"
transmission_selected_value = "Manual"

def pred_price():
    try:
        input_values = []

        input_values.append(int(vehicle_age_entry.get()))
        input_values.append(int(km_driven_entry.get()))
        input_values.append(float(mileage_entry.get()))
        input_values.append(int(engine_entry.get()))
        input_values.append(float(max_power_entry.get()))

        seat_val = int(seats_entry.get())
        if seat_val <= 7:
            input_values.append(seat_val)
        else:
            price_label.config(text="Invalid seat number")
            return

        # Seller Encoding
        if seller_selected_value == "Dealer":
            input_values.extend([1, 0, 0])
        elif seller_selected_value == "Individual":
            input_values.extend([0, 1, 0])
        else:
            input_values.extend([0, 0, 1])

        # Fuel Encoding
        fuel_dict = {
            "CNG": [1, 0, 0, 0, 0],
            "Diesel": [0, 1, 0, 0, 0],
            "Electric": [0, 0, 1, 0, 0],
            "LPG": [0, 0, 0, 1, 0],
            "Petrol": [0, 0, 0, 0, 1]
        }
        input_values.extend(fuel_dict.get(fuel_selected_value))

        # Transmission Encoding
        if transmission_selected_value == "Automatic":
            input_values.extend([1, 0])
        else:
            input_values.extend([0, 1])

        if len(input_values) == 16:
            input_scaled = scaler.transform([input_values])
            prediction = model.predict(input_scaled)[0]
            prediction = format_value(prediction)

            price_label.config(text=f"Predicted Price: ₹ {prediction}")
        else:
            price_label.config(text="Missing values!")

    except Exception as e:
        price_label.config(text=f"Error: {e}")

# GUI Setup
root = Tk()
root.geometry("700x750")
root.title("Car Price Predictor")
root.config(bg="black")
root.resizable(False, False)

title_label = Label(root, text="Car Price Predictor",
                    bg="black", fg="green",
                    font=("Arial", 28, "bold"))
title_label.pack(pady=20)

main_frame = Frame(root, bg="black")
main_frame.pack()

def create_labeled_entry(parent, text, row):
    label = Label(parent, text=text, bg="black", fg="white",
                  font=("Arial", 16, "bold"))
    label.grid(row=row, column=0, padx=20, pady=10, sticky="w")

    entry = Entry(parent, font=("Arial", 14), width=25)
    entry.grid(row=row, column=1, padx=20, pady=10)

    return entry

# Inputs
car_name_entry = create_labeled_entry(main_frame, "Car Name", 0)
vehicle_age_entry = create_labeled_entry(main_frame, "Vehicle Age", 1)
km_driven_entry = create_labeled_entry(main_frame, "KM Driven", 2)
mileage_entry = create_labeled_entry(main_frame, "Mileage", 3)
engine_entry = create_labeled_entry(main_frame, "Engine", 4)
max_power_entry = create_labeled_entry(main_frame, "Max Power", 5)
seats_entry = create_labeled_entry(main_frame, "Seats", 6)

# Seller Type
Label(main_frame, text="Seller Type", bg="black", fg="white",
      font=("Arial", 16, "bold")).grid(row=7, column=0, sticky="w", padx=20)

seller_var = StringVar(value="Dealer")

def update_seller():
    global seller_selected_value
    seller_selected_value = seller_var.get()

seller_frame = Frame(main_frame, bg="black")
seller_frame.grid(row=7, column=1)

for text in ["Dealer", "Individual", "Trustmark Dealer"]:
    Radiobutton(seller_frame, text=text, variable=seller_var, value=text,
                command=update_seller, bg="black", fg="white",
                selectcolor="black").pack(side=LEFT)

# Fuel Type
Label(main_frame, text="Fuel Type", bg="black", fg="white",
      font=("Arial", 16, "bold")).grid(row=8, column=0, sticky="w", padx=20)

fuel_var = StringVar(value="Petrol")

def update_fuel():
    global fuel_selected_value
    fuel_selected_value = fuel_var.get()

fuel_frame = Frame(main_frame, bg="black")
fuel_frame.grid(row=8, column=1)

for text in ["CNG", "Diesel", "Electric", "LPG", "Petrol"]:
    Radiobutton(fuel_frame, text=text, variable=fuel_var, value=text,
                command=update_fuel, bg="black", fg="white",
                selectcolor="black").pack(side=LEFT)

# Transmission
Label(main_frame, text="Transmission", bg="black", fg="white",
      font=("Arial", 16, "bold")).grid(row=9, column=0, sticky="w", padx=20)

trans_var = StringVar(value="Manual")

def update_trans():
    global transmission_selected_value
    transmission_selected_value = trans_var.get()

trans_frame = Frame(main_frame, bg="black")
trans_frame.grid(row=9, column=1)

for text in ["Manual", "Automatic"]:
    Radiobutton(trans_frame, text=text, variable=trans_var, value=text,
                command=update_trans, bg="black", fg="white",
                selectcolor="black").pack(side=LEFT)

# Button
predict_btn = Button(root, text="Predict Price",
                     command=pred_price,
                     bg="green", fg="white",
                     font=("Arial", 18, "bold"),
                     width=20)
predict_btn.pack(pady=30)

# Output
price_label = Label(root, text="Predicted Price: ₹ 0",
                    bg="black", fg="white",
                    font=("Arial", 20, "bold"))
price_label.pack()

root.mainloop()