# # How to setup

```bash
npm ci
```

ou 

```bash
npm i
```

# How to run

```bash
npm run dev
```

# REST API request

Use [`fetch`](https://developer.mozilla.org/fr/docs/Web/API/Fetch_API/Using_Fetch) utility function. :warning: Some API are restrictive on requests and can disable CORS! In this case you will not be able to request the REST API from the Node application.

In this case, you shall request the target REST API from your own REST API (eg. built with Flask) and only request your own REST API with `fetch`. This design pattern is called a proxy (in this case your own REST API is a proxy).