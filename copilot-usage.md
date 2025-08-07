# Main functional requiurements for the system
1. Public web interface showing basic information about each and every user with Copilot seat assigned. We can sort the data by any column.
   1. User's name
   2. User's email
   3. User's GitHub username
   4. USer's Copilot seat status
   5. User's Copilot seat expiration date
   6. User's Copilot premium status (how many percent used)
   7. User's activity counts by each type
2. Data retreival from GitHub API to get the data required for the public web interface.
3. Scheduled job to update the data from 2. into the database so that we can show the latest data on the public web interface both as a latest status and as a historical data.
   1. Scheduled job to update the data every 24 hours.

# Technical requirements for the system
1. The system should be built using modern web technologies, data are stored in a database.
2. Database can be SQLite3 for simplicity, but should be easily replaceable with PostgreSQL or MySQL.