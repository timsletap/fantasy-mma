# Product Requirements Document (PRD): MMA Fantasy Platform

## 1. Document Overview
**Project:** MMA Fantasy Data Infrastructure & Gaming Platform  
**Status:** Technical Draft  
**Version:** 1.0  
**Primary Objective:** To build a scalable, data-driven fantasy sports ecosystem that allows users to compete in event-based MMA contests using real-world performance metrics.

---

## 2. Product Vision
Unlike traditional seasonal sports (NFL/NBA), MMA is event-driven. This platform aims to provide a high-frequency, "burst-ready" fantasy experience where users can draft rosters for specific fight cards. The core value proposition is **data accuracy** and **near real-time scoring updates**.

---

## 3. Target User Personas
1.  **The Analyst:** Hardcore fan who uses the `/v1/fighters` and `/v1/search` endpoints to find statistical edges.
2.  **The Casual Player:** Joins public leagues 1-2 hours before the Main Card starts.
3.  **The Developer:** Consumes the REST API to build third-party tools or visualization dashboards.

---

## 4. Functional Requirements (FR)

### 4.1 Data Acquisition & Processing (The Engine)
* **FR1: Automated Ingestion:** The system must automatically scrape `UFCStats.com` and `Wikipedia` after every event.
* **FR2: Data Integrity:** Implement a reconciliation service to handle name variations (e.g., "Jon Jones" vs "Jonathan Jones").
* **FR3: Event Lifecycle:** * *Upcoming:* Scrape bout orders 7 days before event.
    * *Weigh-ins:* Update fighter status (Active/Scratched) 24h before event.
    * *Post-Fight:* Finalize stats within 60 minutes of the final bout.

### 4.2 Fantasy Gameplay Logic
* **FR4: Salary Cap System:** * Fighters must be assigned a dynamic "Salary" based on betting odds or recent performance.
    * Standard Roster: 6 fighters within a $50,000 budget.
* **FR5: Scoring Matrix:** * **Striking:** +0.5 pts per Significant Strike.
    * **Grappling:** +5 pts per Takedown; +3 pts per Submission Attempt.
    * **Defense:** +0.5 pts per Takedown Defended.
    * **Bonuses:** +90 pts for 1st Round Finish; +30 pts for 3rd Round Finish; +30 pts for Decision Win.

### 4.3 User & League Management
* **FR6: Lineup Submission:** Users must submit lineups before the "Lock Time" (usually the start of the first prelim fight).
* **FR7: League Creation:** Support for "Global" (public) and "Private" (invite-only via code) leagues.

---

## 5. Technical Requirements & Infrastructure

### 5.1 Backend Performance
* **Concurrency:** Use **Celery** to ensure that heavy scraping tasks do not degrade API performance for users checking scores.
* **Latency:** API response times for `GET /v1/events` must be $< 200ms$ under a load of 100 concurrent users.
* **Caching:** Implement a 5-minute TTL (Time To Live) cache in **Redis** for all active event endpoints.

### 5.2 Database Schema Requirements
The developers must extend the current schema to include:
* `user_lineups`: Mapping `user_id`, `event_id`, and `fighter_ids[]`.
* `leaderboards`: Aggregate scores per user per event.
* `audit_log`: Track changes in fighter stats to ensure transparency in scoring corrections.

---

## 6. API Endpoints (Required Extensions)
* `POST /v1/lineups` - Submit a new roster.
* `GET /v1/leagues/{id}/standings` - Live rankings for a specific league.
* `GET /v1/scoring/live/{event_id}` - Stream or poll for live point accumulation.

---

## 7. Non-Functional Requirements (NFR)
* **Scalability:** The system must support horizontal scaling via Docker/K8s to handle 10x traffic spikes during UFC "Numbered" events (PPVs).
* **Reliability:** 99.9% uptime during the "Event Window" (Saturday 6:00 PM – Sunday 2:00 AM EST).
* **Security:** JWT-based authentication for all user-specific endpoints.

---

## 8. Success Metrics (KPIs)
* **Data Latency:** Time from the "Official Result" to "Fantasy Points Updated." Target: $< 30$ mins.
* **System Load:** CPU/Memory usage during peak event hours should not exceed 70%.
* **User Retention:** Percentage of users who set a lineup for more than two consecutive events.

---

## 9. Roadmap
* **Phase 1 (Current):** Data Infrastructure, Scrapers, and Basic API.
* **Phase 2:** User Authentication, Salary Cap Logic, and Lineup Submission.
* **Phase 3:** Live Scoring Updates, Push Notifications, and Mobile App Integration.