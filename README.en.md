# Planeja Trip

[Português](README.md)

Planeja Trip 4.1 is a Brazilian Portuguese agent skill for planning trips, day trips and holidays. It starts with a budget-first interview, researches door-to-door transport, accommodation, activities, costs and weather, and delivers a standalone HTML guide with four comparable options. Each option includes sources and budget status. When too few options are viable, the remaining tabs explain what blocked them. Travelers handle booking and payment.

Each itinerary lists healthcare services and essential shops with addresses, route distances, and estimated travel times from the accommodation or reference point when available. The weather panel is centered on phones and fits within its card on desktop.

To install, clone this repository and copy the complete `skills/planejar-viagem` folder into your agent's skills directory. Keep `assets/` and `references/` next to `SKILL.md`. You can also [save TripMobile.md](https://github.com/borbollanetwork/planeja-trip/raw/refs/heads/main/mobile/TripMobile.md) and give the standalone v4.1 Markdown directly to the agent.

## Plan on your phone

> **Recommended agent:** for the best Planeja Trip experience, use **Gemini**. **Claude** is the recommended alternative.

1. [Open the raw TripMobile.md](https://github.com/borbollanetwork/planeja-trip/raw/refs/heads/main/mobile/TripMobile.md) on your phone and save the file. The [file page](mobile/TripMobile.md) also has a download button.
2. Start a new chat in the Gemini or Claude app or website and attach the Markdown. If file upload is unavailable, paste the entire document.
3. Ask the agent to use the file to plan your trip. Answer the interview or share your budget, origin, destination, dates and preferences in one message.
4. Open the resulting HTML guide in your phone browser. If the agent returns code, save it with a mobile text editor using the `.html` extension and open the file.

See [agent instructions](AGENTS.md), [privacy](docs/PRIVACY.md), [testing](docs/TESTING.md) and [project state](docs/PROJECT_STATE.md).

## Credits

[Eric Paulo](https://github.com/eep0x10) started the project and gave permission to build on it. [Renato Borbolla](https://github.com/borbollanetwork) developed the v4.1 update.
