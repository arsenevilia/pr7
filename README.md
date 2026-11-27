# Практична робота №7. Статичний аналіз коду (SonarQube)
Варіант 3 — конвертер валют (Python).

- `before/` — код з навмисними проблемами (дублювання, невикористані змінні та параметри, магічні числа, ділення на нуль);
- `after/` — виправлений код;
- `screenshots/` — скріншоти SonarQube до і після.

Запуск SonarQube:

    docker run -d --name sonarqube -p 9000:9000 sonarqube:community

Аналіз (з папки before або after):

    docker run --rm --network host -e SONAR_HOST_URL=http://localhost:9000 -e SONAR_TOKEN=<токен> -v "$PWD:/usr/src" sonarsource/sonar-scanner-cli
