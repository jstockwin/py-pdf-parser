# Security Policy

## Scope

py-pdf-parser is designed to be run on trusted input only. It does not validate or sandbox PDFs, and it does not limit the time or memory used to process them.

Excessive resource usage (for example slow parsing, high memory usage or deep recursion) caused by a large or specially crafted PDF is therefore not considered a security vulnerability. Please report it as a normal bug, using a public issue. We are happy to improve performance where it is practical.

If you need to process PDFs from untrusted sources, you are responsible for isolating the process and applying your own file size, memory and time limits.

If you believe you have found any other kind of vulnerability, please report it privately as described below.

## Reporting a Vulnerability

Please do not use public GitHub issues to report a security vulnerability.

Instead, please send an email directly to jstockwin@gmail.com. Do not include any sensitive information in your email. Do try to include as much information as possible to help us understand the issue.
