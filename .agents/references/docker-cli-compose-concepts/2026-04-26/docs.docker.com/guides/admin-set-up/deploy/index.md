<!--
source: https://docs.docker.com/guides/admin-set-up/deploy/
retrieved: 2026-04-26T20:21:46.867720+00:00
final_url: https://docs.docker.com/guides/admin-set-up/deploy/
content_type: text/markdown
-->

# Deploy your Docker setup


> [!WARNING]
>
> Communicate with your users before proceeding, and confirm that your IT and
> MDM teams are prepared to handle any unexpected issues, as these steps will
> affect all existing users signing into your Docker organization.

## Enforce SSO

Enforcing SSO means that anyone who has a Docker profile with an email address
that matches your verified domain must sign in using your SSO connection. Make
sure the Identity provider groups associated with your SSO connection cover all
the developer groups that you want to have access to the Docker subscription.

For instructions on how to enforce SSO, see [Enforce SSO](/enterprise/security/single-sign-on/connect/).

## Deploy configuration settings and enforce sign-in to users

Have the MDM team deploy the configuration files for Docker to all users.

## Next steps

Congratulations, you've successfully completed the admin implementation process
for Docker.

To continue optimizing your Docker environment:

- Review your [organization's usage data](/admin/insights/) to track adoption
- Monitor [Docker Scout findings](/scout/explore/analysis/) for security insights
- Explore [additional security features](/enterprise/security/) to enhance your configuration
