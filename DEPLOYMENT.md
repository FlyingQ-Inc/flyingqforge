# Domain cutover

Use the project repository `FlyingQ-Inc/flyingqforge`, not the user-level
`FlyingQ-Inc.github.io` repository or the `SIP_Project` repository. Use the apex
as canonical and `www` as a redirect.

1. Verify `flyingqforge.com` from the FlyingQ-Inc account's Pages settings.
   Add only the GitHub-generated ownership TXT record in DNS and complete verification.
2. In the Forge repository’s Pages settings, save `flyingqforge.com` under Custom domain.
3. In Squarespace DNS, remove the old Squarespace web-only apex A records and
   replace them with the four GitHub Pages A records: `185.199.108.153`,
   `185.199.109.153`, `185.199.110.153`, and `185.199.111.153`. Update the
   `www` CNAME to `flyingq-inc.github.io`. Do not change MX, SPF, DKIM,
   DMARC, other TXT records, or nameservers.
4. After GitHub's DNS check and certificate issuance, enable Enforce HTTPS.
   Test HTTPS at both hosts, both apps, and the unchanged portfolio.

References:
- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages
- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
