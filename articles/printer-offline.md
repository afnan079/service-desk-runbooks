# Printer offline or jobs stuck

## Symptoms

Jobs queue but nothing prints.

## Steps

1. Ask whether anyone else can print to it. That separates a printer fault from a PC fault.
2. Ping the printer's IP. No reply points to power, cable or a changed address.
3. Compare the port's IP in Printer properties with the printer's own network page.
4. For stuck jobs, clear the queue. **This deletes every queued job, so on a print server warn other users first.** Stop the Print Spooler service, delete the files in `C:\Windows\System32\spool\PRINTERS`, then start the service.
5. Print a test page.

## Confirm the fix

The test page prints, and the queue is empty.

## Escalate when

Escalate if the same printer has 4 or more tickets in a week. It needs a problem record, not another restart.
