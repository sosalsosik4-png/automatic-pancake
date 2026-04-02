const I18N = {
  ru: {
    brand_sub:'Умный онлайн-дневник', dashboard:'Главная', courses:'Курсы', schedule:'Расписание', grades:'Оценки',
    attendance:'Посещаемость', assignments:'Задания', announcements:'Объявления', messages:'Сообщения', profile:'Профиль',
    teacher_panel:'Панель преподавателя', welcome_back:'С возвращением', login:'Вход', register:'Регистрация',
    hero_badge:'Анимированная студенческая платформа', hero_title:'Красивый LMS с тёмной и светлой темой, языками и современным UX',
    hero_text:'Курсы, оценки, посещаемость, расписание, задания, чат, уведомления и панель преподавателя в одном стильном проекте.',
    start_now:'Начать', admin_register:'Регистрация админа', analytics:'Аналитика', student_progress:'прогресс студента',
    average_grade:'Средний балл', deadlines:'Дедлайны', attendance_rate:'Посещаемость', today_schedule:'Сегодняшнее расписание',
    latest_grades:'Последние оценки', upcoming_assignments:'Ближайшие задания', no_classes_today:'Сегодня пар нет',
    no_assignments:'Пока нет заданий', no_announcements:'Пока нет объявлений', no_grades:'Оценок пока нет', search:'Поиск',
    course:'Курс', task:'Задание', score:'Балл', student_register:'Регистрация студента', password:'Пароль',
    repeat_password:'Повтори пароль', create_account:'Создать аккаунт', invite_code:'Инвайт-код', create_admin:'Создать админа',
    edit_profile:'Редактировать профиль', save_changes:'Сохранить изменения', group:'Группа', avatar_url:'Ссылка на аватар',
    enter:'Войти', course_progress:'Прогресс курса', recent_attendance:'Последняя посещаемость',
    username:'Имя пользователя', student_id:'Student ID', light_mode:'Светлая тема', dark_mode:'Тёмная тема'
  },
  uz: {
    brand_sub:'Aqlli onlayn kundalik', dashboard:'Bosh sahifa', courses:'Kurslar', schedule:'Jadval', grades:'Baholar',
    attendance:'Davomat', assignments:'Vazifalar', announcements:'E’lonlar', messages:'Xabarlar', profile:'Profil',
    teacher_panel:"O‘qituvchi paneli", welcome_back:'Qaytganingiz bilan', login:'Kirish', register:"Ro‘yxatdan o‘tish",
    hero_badge:'Animatsiyali talabalar platformasi', hero_title:'Qorong‘i va yorug‘ rejim, tillar va zamonaviy UX bilan chiroyli LMS',
    hero_text:'Kurslar, baholar, davomat, jadval, vazifalar, chat, bildirishnomalar va o‘qituvchi paneli bir platformada.',
    start_now:'Boshlash', admin_register:'Admin ro‘yxati', analytics:'Analitika', student_progress:'talaba progressi',
    average_grade:'O‘rtacha baho', deadlines:'Muddatlar', attendance_rate:'Davomat', today_schedule:'Bugungi jadval',
    latest_grades:'So‘nggi baholar', upcoming_assignments:'Yaqin vazifalar', no_classes_today:"Bugun dars yo‘q",
    no_assignments:"Vazifalar yo‘q", no_announcements:"E’lonlar yo‘q", no_grades:"Baholar hali yo‘q", search:'Qidirish',
    course:'Kurs', task:'Vazifa', score:'Ball', student_register:"Talaba ro‘yxati", password:'Parol',
    repeat_password:'Parolni takrorlang', create_account:'Hisob yaratish', invite_code:'Taklif kodi', create_admin:'Admin yaratish',
    edit_profile:'Profilni tahrirlash', save_changes:'Saqlash', group:'Guruh', avatar_url:'Avatar havolasi',
    enter:'Kirish', course_progress:'Kurs progressi', recent_attendance:'So‘nggi davomat',
    username:'Foydalanuvchi nomi', student_id:'Student ID', light_mode:'Yorug‘ rejim', dark_mode:'Qorong‘i rejim'
  },
  en: {
    brand_sub:'Smart student diary', dashboard:'Dashboard', courses:'Courses', schedule:'Schedule', grades:'Grades',
    attendance:'Attendance', assignments:'Assignments', announcements:'Announcements', messages:'Messages', profile:'Profile',
    teacher_panel:'Teacher Panel', welcome_back:'Welcome back', login:'Login', register:'Register',
    hero_badge:'Animated student platform', hero_title:'A beautiful LMS with dark mode, light mode, languages and modern UX',
    hero_text:'Courses, grades, attendance, schedule, tasks, chat, notifications and teacher dashboard in one stylish project.',
    start_now:'Start now', admin_register:'Admin registration', analytics:'Analytics', student_progress:'student progress',
    average_grade:'Average grade', deadlines:'Deadlines', attendance_rate:'Attendance rate', today_schedule:"Today's schedule",
    latest_grades:'Latest grades', upcoming_assignments:'Upcoming assignments', no_classes_today:'No classes today',
    no_assignments:'No assignments', no_announcements:'No announcements', no_grades:'No grades yet', search:'Search',
    course:'Course', task:'Task', score:'Score', student_register:'Student registration', password:'Password',
    repeat_password:'Repeat password', create_account:'Create account', invite_code:'Invite code', create_admin:'Create admin',
    edit_profile:'Edit profile', save_changes:'Save changes', group:'Group', avatar_url:'Avatar URL',
    enter:'Enter', course_progress:'Course progress', recent_attendance:'Recent attendance',
    username:'Username', student_id:'Student ID', light_mode:'Light mode', dark_mode:'Dark mode'
  }
};

function getSafeLang(lang) {
  return Object.prototype.hasOwnProperty.call(I18N, lang) ? lang : 'ru';
}

function applyLang(lang) {
  const safeLang = getSafeLang(lang);
  document.documentElement.dataset.lang = safeLang;
  document.documentElement.lang = safeLang;
  try { localStorage.setItem('lang', safeLang); } catch (e) {}

  const switcher = document.querySelector('#langSwitcher');
  if (switcher) switcher.value = safeLang;

  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.dataset.i18n;
    const text = I18N[safeLang]?.[key];
    if (text) el.textContent = text;
  });
}

function applyTheme(theme) {
  const safeTheme = theme === 'light' ? 'light' : 'dark';
  document.documentElement.dataset.theme = safeTheme;
  try { localStorage.setItem('theme', safeTheme); } catch (e) {}

  const themeBtn = document.getElementById('themeToggle');
  if (themeBtn) {
    const label = safeTheme === 'dark' ? (I18N[getSafeLang(localStorage.getItem('lang') || 'ru')]?.light_mode || 'Light mode') : (I18N[getSafeLang(localStorage.getItem('lang') || 'ru')]?.dark_mode || 'Dark mode');
    themeBtn.setAttribute('title', label);
    themeBtn.innerHTML = safeTheme === 'dark'
      ? '<i class="bi bi-sun-fill"></i>'
      : '<i class="bi bi-moon-stars-fill"></i>';
  }
}

function initUI() {
  const savedLang = getSafeLang((() => { try { return localStorage.getItem('lang') || 'ru'; } catch (e) { return 'ru'; } })());
  const savedTheme = (() => { try { return localStorage.getItem('theme') || 'dark'; } catch (e) { return 'dark'; } })();

  applyLang(savedLang);
  applyTheme(savedTheme);

  const switcher = document.getElementById('langSwitcher');
  if (switcher) {
    switcher.addEventListener('change', (e) => {
      applyLang(e.target.value);
      applyTheme(document.documentElement.dataset.theme || 'dark');
    });
  }

  const toggle = document.getElementById('themeToggle');
  if (toggle) {
    toggle.addEventListener('click', () => {
      const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      applyTheme(next);
    });
  }

  document.querySelectorAll('.sidebar-nav .nav-link').forEach((link) => {
    if (link.href === window.location.href) {
      link.classList.add('active');
    }
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initUI);
} else {
  initUI();
}
