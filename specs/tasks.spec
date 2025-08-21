# Task Management API Tests

## Create Task
* I create a task with title "Test Task" and description "Test Description"
* The task should be created successfully

## Get Task by ID
* I create a task with title "Get Task Test" and description "Test getting task by ID"
* The task should be created successfully
* I get the task by ID
* I should receive the task details

## Get All Tasks
* I create a task with title "Task 1" and description "First task"
* The task should be created successfully
* I get all tasks
* I should receive a list of tasks
* The list should contain 1 task

## Update Task Title
* I create a task with title "Original Title" and description "Original Description"
* The task should be created successfully
* I update the task title to "Updated Title"
* The task should be updated successfully
* The task title should be "Updated Title"

## Update Task Status
* I create a task with title "Status Task" and description "Task for status update"
* The task should be created successfully
* I update the task status to "в работе"
* The task should be updated successfully
* The task status should be "в работе"

## Complete Task Workflow
* I create a task with title "Workflow Task" and description "Complete workflow test"
* The task should be created successfully
* I update the task status to "в работе"
* The task should be updated successfully
* I update the task status to "завершено"
* The task should be updated successfully
* The task status should be "завершено"

## Delete Task
* I create a task with title "Task to Delete" and description "This task will be deleted"
* The task should be created successfully
* I delete the task
* The task should be deleted successfully
* I try to get the deleted task
* I should receive a not found error

## Validation Tests
* I create a task with invalid data
* I should receive a validation error