# Quorvia ERP — User Guide (Sample)

*Fictitious sample data for the C978 course (v3.0). Quorvia Electronics Pte Ltd, Quorvia ERP, all SKUs, codes and figures are invented. Use it to build and test your RAG chatbot.*

## About Quorvia ERP

Quorvia Electronics Pte Ltd designs and distributes microcontroller boards, sensor modules, power supplies and touch displays from Singapore. All sales, purchasing, inventory and finance work runs in one system, **Quorvia ERP**, which has four modules:

- **Sales** (order-to-cash): quotations, sales orders, deliveries, invoices and customer returns (RMA).
- **Purchasing** (procure-to-pay): purchase requisitions, purchase orders and supplier invoices.
- **Inventory**: stock enquiry, goods receipts, transfers between warehouses and stock adjustments.
- **Finance**: general ledger, accounts receivable, accounts payable and month-end close.

Sign in at the ERP portal with your staff ID and password. Your role decides which menus you can see.

## Create a sales order

1. Go to **Sales → Orders → New Sales Order**.
2. Enter the customer code (for example `CUST-10482`). The customer's payment terms and credit limit load automatically.
3. Add one line per SKU with the quantity and requested delivery date.
4. Click **Check Availability**. Quorvia ERP shows the **ATP (available-to-promise)** quantity for each line.
5. Click **Save**. The system gives the order a number in the format `SO-2026-#####` and runs an automatic credit check before the order can be released to the warehouse.

## Raise a purchase requisition and purchase order

1. Go to **Purchasing → Requisitions → New Requisition**.
2. Enter the supplier, SKU or service, quantity, unit price and cost centre.
3. Submit the requisition. It is routed for approval according to the **PO approval matrix** (see the Policies & Approval Matrix).
4. Once approved, the requisition converts automatically into a purchase order numbered `PO-2026-#####`, which is emailed to the supplier.
5. A supplier invoice is paid only after a **three-way match**: the purchase order, the goods receipt and the supplier invoice must agree on quantity and price.

## Receive goods

1. Go to **Inventory → Goods Receipt** and scan or enter the PO number.
2. Confirm the quantity received for each line and the receiving warehouse.
3. Post the receipt. Quorvia ERP creates a goods receipt note numbered `GRN-2026-#####` and updates stock on hand.

## Check stock

Go to **Inventory → Stock Enquiry** and search by SKU. For each warehouse the screen shows **On Hand**, **Reserved** (allocated to open sales orders) and **Available** quantities. Stock figures are live, so always check Stock Enquiry rather than relying on an old report.

## Warehouses

| Code | Location | Use |
|---|---|---|
| `WH-SG01` | Tuas, Singapore | Main distribution centre for Singapore and export orders |
| `WH-MY01` | Johor Bahru, Malaysia | Overflow stock and Malaysian customers |

To move stock between warehouses use **Inventory → Transfers → New Transfer Order**.

## Product master (sample SKUs)

| SKU | Description | Unit | Home warehouse | Supplier lead time | Reorder point |
|---|---|---|---|---|---|
| `QV-MCU-210` | Microcontroller development board, 32-bit | EA | WH-SG01 (Tuas) | 4 weeks | 500 units |
| `QV-SNS-T100` | Temperature and humidity sensor module | EA | WH-SG01 (Tuas) | 3 weeks | 1,000 units |
| `QV-PSU-65W` | 65 W industrial power supply unit | EA | WH-MY01 (Johor Bahru) | 6 weeks | 200 units |
| `QV-DSP-7IN` | 7-inch capacitive touch display | EA | WH-SG01 (Tuas) | 8 weeks | 150 units |
| `QV-RES-10K` | 10 kΩ SMD resistor | REEL (5,000 pcs) | WH-SG01 (Tuas) | 2 weeks | 40 reels |

When available stock falls below the reorder point, Quorvia ERP creates a draft purchase requisition for the buyer to review.
