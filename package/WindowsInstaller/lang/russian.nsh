/*
FreeCAD Installer Language File
Language: Russian
*/

!insertmacro LANGFILE_EXT "Russian"

${LangFileString} TEXT_INSTALL_CURRENTUSER "(Установлено для текущего пользователя)"

${LangFileString} TEXT_WELCOME "Этот мастер проведет вас через процесс установки $(^NameDA). $\r$\n\
				$\r$\n\
				$_CLICK"

${LangFileString} TEXT_FINISH_WEBSITE "Перейти на github.com/Talesdaniel0/TD-Tech за новостями, поддержкой и советами"

${LangFileString} SecFileAssocTitle "Ассоциации файлов"
${LangFileString} SecDesktopTitle "Значок на рабочем столе"

${LangFileString} SecCoreDescription "Файлы TD Tech."
${LangFileString} SecFileAssocDescription "Файлы с расширением .FCStd будут автоматически открываться в TD Tech."
${LangFileString} SecDesktopDescription "Значок TD Tech на рабочем столе."

${LangFileString} AlreadyInstalled "TD Tech ${APP_SERIES_KEY2} уже установлен!$\r$\n\
				Вы все равно хотите установить TD Tech поверх существующей версии?"
${LangFileString} NewerInstalled "Вы пытаетесь установить более старую версию TD Tech, чем уже установленная.$\r$\n\
				  Если вы действительно хотите этого, то сначала необходимо удалить существующий TD Tech $OldVersionNumber."

${LangFileString} FinishPageRun "Запустить TD Tech"

${LangFileString} UnNotInRegistryLabel "Не удалось найти TD Tech в реестре.$\r$\n\
					Ярлыки на рабочем столе и в меню Пуск не будут удалены."
${LangFileString} UnInstallRunning "Вы должны сначала закрыть TD Tech!"
${LangFileString} UnNotAdminLabel "Необходимо иметь права администратора для удаления TD Tech!"
${LangFileString} UnReallyRemoveLabel "Вы действительно хотите полностью удалить TD Tech и все его компоненты?"
${LangFileString} UnFreeCADPreferencesTitle 'Пользовательские настройки TD Tech'

${LangFileString} SecUnPreferencesDescription 'Удалить настройки TD Tech$\r$\n\
						(каталог $\"$AppPre\username\$\r$\n\
						$AppSuff\$\r$\n\
						${APP_DIR_USERDATA}$\")$\r$\n\
						для вас или для всех пользователей (если вы администратор).'
${LangFileString} SecUnProgramFilesDescription "Удалить TD Tech и все его компоненты."
