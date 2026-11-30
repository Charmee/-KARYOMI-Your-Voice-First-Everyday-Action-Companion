# Laravel API setup

Create a fresh Laravel 11 project in this folder (`composer create-project laravel/laravel .`) and then keep/merge the supplied `routes/api.php`, `app/Models/Task.php`, controller and migration into it. The framework bootstrap files are intentionally not duplicated here. Install API routing if your Laravel version prompts for it (`php artisan install:api`). Configure PostgreSQL in `.env`, then run `php artisan migrate`.

Endpoints: `GET /api/health`, `GET /api/tasks`, `POST /api/tasks`, `PATCH /api/tasks/{id}`, `DELETE /api/tasks/{id}`.
