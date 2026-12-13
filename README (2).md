# Restaurant Bill Splitter

Beginner final project for the course *Thinking in Algorithms and in Complexity*.

A simple console program for a restaurant. The user makes an order from the menu, can change it, and then splits the bill between people. The bill includes a 10% service charge and a tip.

## Features

| # | Option | What it does |
|---|---|---|
| 1 | Show menu | Shows 7 dishes with prices in tenge (KZT) |
| 2 | Search dish | Finds dishes by part of the name |
| 3 | Add dish | Adds a dish by its number, 1–20 pieces |
| 4 | Change amount | Changes how many of a dish are in the order |
| 5 | Remove dish | Deletes a dish from the order |
| 6 | Show my order | Shows the order and the subtotal |
| 7 | Split the bill | Adds service and tip, shows how much each person pays |
| 0 | Exit | Ends the program |

## How to run (VS Code)

1. Install Python 3 and the **Python** extension in VS Code.
2. Open `restaurant_bill_splitter.py`.
3. Right-click in the code → **Run Python File in Terminal**, or type in the terminal:
   ```
   python restaurant_bill_splitter.py
   ```

Nothing needs to be installed: only standard Python is used.

## How the bill is calculated

```
service = subtotal × 10 // 100
tip     = subtotal × tip% // 100
total   = subtotal + service + tip
each    = round(total / people)
```

`//` divides and drops the decimal part, so the money is in whole tenge.

## Data structures

| Structure | Holds | Why |
|---|---|---|
| Dictionary `menu` | dish → price | The price is found by the dish name in one step |
| Dictionary `order` | dish → amount | A dish is easy to add, change or delete |
| List `names` | dish names in order | The user chooses a dish by its number |

## Algorithms

- **Linear search** in `search_dish()`: checks every dish one by one. Time: O(n).
- **Sum in a loop** in `get_subtotal()`: adds price × amount for every dish. Time: O(n).

n is the number of dishes.

## Functions (11)

`get_number`, `show_menu`, `search_dish`, `add_dish`, `choose_from_order`, `change_amount`, `remove_dish`, `get_subtotal`, `show_order`, `split_bill`, `main`

## Input validation

`get_number()` asks again until the input is correct. Letters, empty input, negative numbers and numbers out of range give a message instead of a crash.

## Test cases

| # | Test | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| 1 | Letters | `abc` | Error, ask again | Please type digits only. | Pass |
| 2 | Empty input | Enter | Error, ask again | Please type digits only. | Pass |
| 3 | Out of range | `9` in main menu | Range message | Please type a number from 0 to 7. | Pass |
| 4 | Negative number | `-1` | Error, ask again | Please type digits only. | Pass |
| 5 | Split an empty order | `7` | Message, no crash | Your order is empty. Add a dish first. | Pass |
| 6 | Search | `TEA`, then `pizza` | Tea / nothing | Found: Tea - 800 KZT / Nothing found. | Pass |
| 7 | Empty search | Enter | Message | You did not type anything. | Pass |
| 8 | Same dish twice | Plov 2, then Plov 1 | Plov x 3 | 1. Plov x 3 | Pass |
| 9 | Amount too big | `25` | Range message | Please type a number from 1 to 20. | Pass |
| 10 | Remove a dish | Remove Coffee | Coffee deleted | Coffee removed. | Pass |
| 11 | Letters for people | `three` | Error, ask again | Please type digits only. | Pass |
| 12 | Full bill | Plov x2, tip 5%, 3 people | 5000 + 500 + 250 = 5750; 1917 each | TOTAL: 5750 KZT; 1917 | Pass |
| 13 | Two people | Salad, tip 0%, 2 people | 2100 + 210 = 2310; 1155 each | TOTAL: 2310 KZT; 1155 | Pass |

## Screenshots

*(Add screenshots from VS Code: the main menu, the order, the split bill, and an error message.)*

## Use of AI tools

I used Claude (AI) to write the first version of the code and the explanations. I studied every line, ran all the tests myself, and can explain how the program works.
