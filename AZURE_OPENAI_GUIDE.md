# Azure OpenAI Integration Guide

This project has been updated to support **Azure OpenAI** in addition to standard OpenAI. Azure OpenAI is often preferred for enterprise use cases due to better compliance, data residency, and service guarantees.

## Configuration

### Option 1: Azure OpenAI (Recommended)

Create or update your `.env` file with Azure OpenAI credentials:

```bash
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your_actual_azure_api_key
AZURE_OPENAI_ENDPOINT=https://aoai-dtid-ptu.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o-ptu
AZURE_OPENAI_API_VERSION=2024-12-01-preview

# Model Configuration
MODEL_ID=gpt-4o
```

### Option 2: Standard OpenAI (Alternative)

If you prefer standard OpenAI, use:

```bash
# Standard OpenAI Configuration
OPENAI_API_KEY=sk-proj-your_openai_key_here

# Model Configuration  
MODEL_ID=gpt-4o-2024-11-20
```

## Getting Your Azure OpenAI Credentials

1. **Azure OpenAI Resource**: Create an Azure OpenAI resource in the Azure portal
2. **API Key**: Found in "Keys and Endpoint" section of your Azure OpenAI resource
3. **Endpoint**: Also in "Keys and Endpoint" section (format: `https://your-resource.openai.azure.com/`)
4. **Deployment**: Create a deployment in Azure OpenAI Studio for your chosen model
5. **API Version**: Use the latest version (e.g., `2024-12-01-preview`)

## Testing Your Configuration

Before running the main pipeline, test your Azure OpenAI setup:

```bash
python test_azure_openai.py
```

This will verify:
- All required environment variables are set
- Azure OpenAI client can be initialized
- Basic chat completion works correctly

## Running the Main Pipeline

Once configuration is verified, run the annotation pipeline:

```bash
# Test with 1 row first
python scripts/dataextract_medsafety.py --rows 1

# Process first 10 rows
python scripts/dataextract_medsafety.py --rows 10

# Process all rows
python scripts/dataextract_medsafety.py --rows all
```

## Key Differences: Azure vs Standard OpenAI

| Aspect | Azure OpenAI | Standard OpenAI |
|--------|--------------|-----------------|
| Authentication | API Key + Endpoint + Deployment | API Key only |
| Model Reference | Deployment name (e.g., "gpt-4o-ptu") | Model name (e.g., "gpt-4o-2024-11-20") |
| API Version | Required (e.g., "2024-12-01-preview") | Not applicable |
| Enterprise Features | ✅ Advanced compliance, data residency | ❌ Limited enterprise features |

## Code Changes Made

The following files were updated to support Azure OpenAI:

1. **`scripts/dataextract_medsafety.py`**:
   - Added `AzureOpenAI` import
   - Updated `MedSafetyAnnotator` constructor to accept Azure parameters
   - Modified API calls to use deployment name for Azure
   - Added environment variable handling for Azure configuration

2. **`.env`**: Added Azure OpenAI environment variables

3. **`test_azure_openai.py`**: Created test script for validation

## Troubleshooting

### Common Issues

**"Missing Azure OpenAI configuration"**
- Ensure all required environment variables are set in `.env`
- Check variable names match exactly (case-sensitive)

**"Authentication failed"**
- Verify your API key is correct and not expired
- Check if your Azure subscription has sufficient credits
- Ensure the deployment name matches exactly

**"Model not found"**
- Verify the deployment name in `AZURE_OPENAI_DEPLOYMENT`
- Ensure the deployment is active in Azure OpenAI Studio
- Check if the model supports the requested API version

### Getting Help

If you encounter issues:
1. Run `python test_azure_openai.py` to isolate the problem
2. Check the Azure OpenAI portal for deployment status
3. Verify your Azure subscription and resource limits
4. Review the error logs in `artifacts/annotation_errors.log`

## Security Notes

- Never commit `.env` files to version control
- Rotate API keys regularly
- Use Azure Key Vault for production deployments
- Monitor usage and costs in the Azure portal