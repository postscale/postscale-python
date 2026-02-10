# Postscale Python SDK

Official Python SDK for the [Postscale](https://postscale.io) email API.

## Installation

```bash
pip install postscale
```

## Usage

```python
from postscale import Postscale

client = Postscale(api_key='ps_live_your_api_key')

result = client.emails.send(
    from_email='hello@yourapp.com',
    to='user@example.com',
    subject='Welcome!',
    html='<h1>Hello World</h1>'
)

print(f'Email sent: {result.id}')
```

### Async

```python
from postscale import AsyncPostscale

client = AsyncPostscale(api_key='ps_live_your_api_key')

result = await client.emails.send(
    from_email='hello@yourapp.com',
    to='user@example.com',
    subject='Welcome!',
    html='<h1>Hello World</h1>'
)
```

## Configuration

```python
client = Postscale(
    api_key='ps_live_your_api_key',
    base_url='https://api.postscale.io',  # default
    timeout=30,                            # default: 30s
    retries=3,                             # default
    debug=False,                           # default
)
```

| Option | Description | Default |
|--------|-------------|---------|
| `api_key` | Your Postscale API key | Required |
| `base_url` | API base URL | `https://api.postscale.io` |
| `timeout` | Request timeout in seconds | `30` |
| `retries` | Number of retry attempts | `3` |
| `debug` | Enable debug logging | `False` |

## API Reference

### Emails

```python
client.emails.send(from_email=..., to=..., subject=..., html=..., text=...)
client.emails.get(email_id)
client.emails.list(**params)
```

### Domains

```python
client.domains.create(name=...)
client.domains.get(domain_id)
client.domains.list()
client.domains.verify(domain_id)
client.domains.delete(domain_id)
```

### Templates

```python
client.templates.create(name=..., subject=..., html=...)
client.templates.get(template_id)
client.templates.list()
client.templates.update(template_id, **params)
client.templates.delete(template_id)
```

### Webhooks

```python
client.webhooks.create(url=..., events=[...])
client.webhooks.get(webhook_id)
client.webhooks.list()
client.webhooks.delete(webhook_id)
```

## Requirements

- Python >= 3.8

## License

MIT
