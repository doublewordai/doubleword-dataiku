# Integrating Dataiku with Snowflake Snowpark Container Service

This guide walks you through an example of how to authenticate Dataiku with Snowflake Snowpark Container Service. This is particularly useful for clients using Snowflake as the compute provider and Dataiku with models hosted by Doubleword. 

## Prerequisites

- Snowflake setup is complete, and you can access a generation model through the Snowflake ingress URL.
- Dataiku DSS instance is installed and running.
- Dataiku Doubleword plugin is installed.

## Step 0: Gather Required Variables for Authentication

### Client ID and Client Secret

To retrieve the Client ID and Client Secret, run the following SQL command in `setup_01_dataiku.sql`:

```sql
CALL SYSTEM$SHOW_OAUTH_CLIENT_SECRETS('OAUTH_DATAIKU_SPCS');
```

Store these values securely for future use.

### Snowflake Account URL

Retrieve the Snowflake account URL from the Snowflake application. It will look something like this:

```
https://<SNOWFLAKE_ACCOUNT_ID>.snowflakecomputing.com
```

### Snowflake Takeoff Ingress URL

To get the ingress URL, run the following SQL command in `takeoff_service.sql`:

```sql
SHOW ENDPOINTS IN SERVICE TAKEOFF_SERVICE;
```

## Step 1: Configure the Plugin in Dataiku

1. Go to the plugins page in Dataiku.
2. Find the "Doubleword Connector" plugin.
3. Click on "Settings" and select "Snowflake login with SSO".

<img width="1489" height="769" alt="Screenshot 2025-09-12 at 12 04 44 PM" src="https://github.com/user-attachments/assets/76512af8-869e-4825-af37-ab3405ae4d77" />

4. Fill out the form with the information gathered in Step 0:

   - **Client ID**: Your Client ID.
   - **Client Secret**: Your Client Secret.
   - **Auth Authorization Endpoint**: `<snowflake account url>/oauth/authorize`
   - **Auth Token Endpoint**: `<snowflake account url>/oauth/token-request`
   - **Scope**: For example, `refresh_token session:role:CONTAINER_USER_ROLE`

5. Save the settings.

## Step 2: Set Up Credentials in Dataiku

1. Click on your profile icon and navigate to `Profile and Settings`.

<img width="618" height="486" alt="oauth-2" src="https://github.com/user-attachments/assets/252b112d-3734-41dc-88ee-0f694d2a3d8d" />

3. Go to the `Credentials` section. You should see a screen similar to this:

<img width="1270" height="690" alt="Screenshot 2025-09-12 at 12 07 18 PM" src="https://github.com/user-attachments/assets/7c3df0a5-36f4-44e2-83fa-dde7dbe33cbb" />

4. Click the blue "Connect" Button which should redirect you to the Snowflake SSO login page:

![SSO login image](assets/oauth-4.png)

5. Complete the login process. Once finished, you will be redirected back to Dataiku.

## Step 3: Create a Connection

Now that authentication is set up, we can create a connection as usual. You should see a form similar to this:

<img width="756" height="653" alt="Screenshot 2025-09-12 at 12 08 54 PM" src="https://github.com/user-attachments/assets/3fbdcbf6-2868-498e-b3dd-309d6c3b9486" />


Fill in the following fields with the correct information:

- **Snowflake Preset:** Select the preset we created in Step 1.
- **Snowflake Account URL:** Use the Snowflake account URL obtained in Step 0.
- **Snowflake Ingress URL:** Enter the Takeoff ingress URL provided by the Snowpark Container Service.
- **Model Name:** Enter the model name you used when spinning up your takeoff service.

With the connection established, you can now run LLM mesh using Dataiku with Snowflake as the compute provider.
