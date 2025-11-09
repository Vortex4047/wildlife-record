# Testing Checklist for Wildlife Conservation System

## Pre-Testing Setup
- [ ] MySQL Server is running
- [ ] Database created using database_schema.sql
- [ ] config.py updated with correct credentials
- [ ] Python dependencies installed (mysql-connector-python)
- [ ] Application launches without errors

---

## Module 1: Dashboard
- [ ] Dashboard displays on startup
- [ ] Total Animals count is correct (should be 5 with sample data)
- [ ] Total Species count is correct (should be 5)
- [ ] Total Zones count is correct (should be 4)
- [ ] Total Rangers count is correct (should be 4)
- [ ] Critical Cases count is correct (should be 1)
- [ ] Endangered species by habitat list displays correctly

---

## Module 2: Species Management

### Add Species
- [ ] Form accepts valid species data
- [ ] Success message appears after adding
- [ ] New species appears in table
- [ ] Required fields validation works (Species_ID, Name, Category)
- [ ] Category dropdown shows all options

### Update Species
- [ ] Clicking table row loads data into form
- [ ] Update button modifies existing record
- [ ] Changes reflect in table immediately
- [ ] Success message appears

### Delete Species
- [ ] Delete button shows confirmation dialog
- [ ] Species is removed from database
- [ ] Table refreshes after deletion
- [ ] Cascade delete works (animals linked to species are also deleted)

### Clear Form
- [ ] Clear button empties all form fields

---

## Module 3: Animal Registration

### Add Animal
- [ ] Form accepts valid animal data
- [ ] Tag ID uniqueness is enforced (try duplicate Tag_ID)
- [ ] Species dropdown populated from database
- [ ] Zone dropdown populated from database
- [ ] Sex radio buttons work correctly
- [ ] Auto-increment Animal_ID works
- [ ] Registration date is set automatically
- [ ] Success message appears

### Update Animal
- [ ] Clicking table row loads data into form
- [ ] Animal_ID field is read-only
- [ ] Update button modifies existing record
- [ ] Changes reflect in table

### Delete Animal
- [ ] Delete button shows confirmation
- [ ] Animal is removed from database
- [ ] Associated health checks are deleted (cascade)

### Search Functionality
- [ ] Search by Tag ID works
- [ ] Partial matches are found
- [ ] "Show All" button restores full list
- [ ] Empty search shows all records

---

## Module 4: Habitat Zone Management

### Add Zone
- [ ] Form accepts valid zone data
- [ ] Required fields validation works (Zone_ID, Name)
- [ ] Area accepts decimal values
- [ ] Success message appears
- [ ] New zone appears in table

### Update Zone
- [ ] Clicking table row loads data
- [ ] Update button modifies record
- [ ] Changes reflect immediately

### Delete Zone
- [ ] Delete button shows confirmation
- [ ] Zone is removed
- [ ] Animals in that zone have Zone_ID set to NULL (SET NULL constraint)

---

## Module 5: Ranger Management

### Add Ranger
- [ ] Form accepts valid ranger data
- [ ] Phone number uniqueness is enforced
- [ ] Zone dropdown populated correctly
- [ ] Success message appears
- [ ] New ranger appears in table

### Update Ranger
- [ ] Clicking table row loads data
- [ ] Update button modifies record
- [ ] Zone assignment can be changed

### Delete Ranger
- [ ] Delete button shows confirmation
- [ ] Ranger is removed
- [ ] Health checks by that ranger have Ranger_ID set to NULL

---

## Module 6: Health Monitoring

### Add Health Check
- [ ] Form accepts valid health data
- [ ] Check_ID is required
- [ ] Animal dropdown populated with nicknames/Tag IDs
- [ ] Ranger dropdown populated correctly
- [ ] Date field defaults to today
- [ ] Condition dropdown shows all options
- [ ] Notes field accepts multi-line text
- [ ] Success message appears for normal conditions
- [ ] **CRITICAL ALERT** popup appears when condition is "Critical"
- [ ] New health check appears in table

### Update Health Check
- [ ] Clicking table row loads data
- [ ] Update button modifies record
- [ ] Critical alert shows if condition changed to Critical

### Delete Health Check
- [ ] Delete button shows confirmation
- [ ] Health check is removed

### Filter Functionality
- [ ] Filter by condition works
- [ ] "All" shows all records
- [ ] Each condition filter shows correct records
- [ ] Critical records highlighted in red

### Visual Indicators
- [ ] Critical condition rows have red background
- [ ] Table displays properly formatted data

---

## Database Integrity Tests

### Foreign Key Constraints
- [ ] Cannot add animal with non-existent Species_ID
- [ ] Cannot add animal with non-existent Zone_ID
- [ ] Cannot add health check with non-existent Animal_ID
- [ ] Deleting species cascades to animals
- [ ] Deleting animal cascades to health checks
- [ ] Deleting zone sets animal Zone_ID to NULL
- [ ] Deleting ranger sets health check Ranger_ID to NULL

### Unique Constraints
- [ ] Duplicate Tag_ID rejected (Animal)
- [ ] Duplicate Phone rejected (Ranger)
- [ ] Duplicate Species_ID rejected
- [ ] Duplicate Zone_ID rejected

### Data Type Validation
- [ ] Age accepts only integers
- [ ] Weight accepts decimal numbers
- [ ] Area accepts decimal numbers
- [ ] Date fields accept valid dates

---

## User Interface Tests

### Navigation
- [ ] All sidebar buttons work
- [ ] Hover effects on menu buttons work
- [ ] Active module displays correctly
- [ ] Exit button shows confirmation dialog

### Forms
- [ ] All input fields are accessible
- [ ] Dropdowns populate correctly
- [ ] Radio buttons work
- [ ] Text areas accept input
- [ ] Buttons have proper styling
- [ ] Form layouts are aligned

### Tables
- [ ] All columns display correctly
- [ ] Column widths are appropriate
- [ ] Scrollbars appear when needed
- [ ] Row selection works
- [ ] Data loads into forms on click

### Messages
- [ ] Success messages appear for successful operations
- [ ] Error messages appear for failures
- [ ] Warning messages appear for validations
- [ ] Confirmation dialogs work

---

## Edge Cases and Error Handling

### Empty Data
- [ ] Empty required fields show warning
- [ ] Optional fields can be left empty
- [ ] NULL values handled correctly

### Invalid Data
- [ ] Non-numeric values in numeric fields rejected
- [ ] Invalid dates rejected
- [ ] SQL injection attempts handled

### Database Errors
- [ ] Connection failure shows error message
- [ ] Query failures show error message
- [ ] Application doesn't crash on errors

### Large Data
- [ ] Tables handle many records
- [ ] Scrolling works with large datasets
- [ ] Search works with many records

---

## Performance Tests
- [ ] Application launches quickly (< 3 seconds)
- [ ] Module switching is instant
- [ ] Database queries execute quickly
- [ ] Table loading is fast
- [ ] No lag in user interactions

---

## Sample Data Verification

### Verify Sample Species
- [ ] SP01 - Bengal Tiger exists
- [ ] SP02 - Indian Elephant exists
- [ ] SP03 - Asiatic Lion exists
- [ ] SP04 - Snow Leopard exists
- [ ] SP05 - One-horned Rhinoceros exists

### Verify Sample Zones
- [ ] Z001 - Kanha Grasslands exists
- [ ] Z002 - Ranthambore Reserve exists
- [ ] Z003 - Kaziranga Wetlands exists
- [ ] Z004 - Gir Forest exists

### Verify Sample Rangers
- [ ] R-45 - Suresh Meena exists
- [ ] R-46 - Priya Sharma exists
- [ ] R-47 - Ravi Kumar exists
- [ ] R-48 - Anjali Desai exists

### Verify Sample Animals
- [ ] Animal with Tag TG-5678 (Sheru) exists
- [ ] Animal with Tag TG-5679 (Rani) exists
- [ ] Animal with Tag EL-1001 (Gajraj) exists
- [ ] Animal with Tag LN-2001 (Simba) exists
- [ ] Animal with Tag SL-3001 (Maya) exists

### Verify Sample Health Checks
- [ ] HC095 - Critical condition for Sheru exists
- [ ] HC096 - Good condition for Rani exists
- [ ] HC097 - Excellent condition for Gajraj exists
- [ ] HC098 - Good condition for Simba exists
- [ ] HC099 - Fair condition for Maya exists

---

## Final Checks
- [ ] All modules tested and working
- [ ] No console errors
- [ ] No database errors
- [ ] All CRUD operations successful
- [ ] All validations working
- [ ] All alerts functioning
- [ ] Application exits cleanly
- [ ] Database connection closes properly

---

## Test Results Summary

**Date Tested:** _______________
**Tested By:** _______________
**Total Tests:** 150+
**Tests Passed:** _______________
**Tests Failed:** _______________
**Critical Issues:** _______________

**Overall Status:** ⬜ PASS  ⬜ FAIL

**Notes:**
_____________________________________________
_____________________________________________
_____________________________________________

---

## Bug Report Template

If you find any issues during testing:

**Bug ID:** _______________
**Module:** _______________
**Severity:** ⬜ Critical  ⬜ High  ⬜ Medium  ⬜ Low
**Description:** _______________
**Steps to Reproduce:**
1. _______________
2. _______________
3. _______________

**Expected Result:** _______________
**Actual Result:** _______________
**Screenshot:** _______________
