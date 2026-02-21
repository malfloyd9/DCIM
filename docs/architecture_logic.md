# DCIM Logic Rules

## 1. Rack Grid System
- The floor is an X, Y grid.
- Rack spacing is roughly 2 feet per grid unit.

## 2. Cable Distance Formula
- Cables must travel from the Device -> Up to Ceiling Tray -> Across to Nexus -> Down to Nexus Port.
- Formula: `(|x1 - x2| + |y1 - y2|) + (Ceiling_Height - Start_U) + (Ceiling_Height - End_U) + Slack`

## 3. Inventory Thresholds
- Default alert: Prompt user to reorder if stock falls below 15% of the "Expected Monthly Use."