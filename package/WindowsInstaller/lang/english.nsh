/*
FreeCAD Installer Language File
Language: English
*/

!insertmacro LANGFILE_EXT "English"

${LangFileString} TEXT_INSTALL_CURRENTUSER "(Installed for Current User)"

${LangFileString} TEXT_WELCOME "This wizard will guide you through the installation of $(^NameDA). $\r$\n\
				$\r$\n\
				$_CLICK"

${LangFileString} TEXT_FINISH_WEBSITE "Visit github.com/Talesdaniel0/TD-Tech/ for the latest news, support and tips"

${LangFileString} SecFileAssocTitle "File associations"
${LangFileString} SecDesktopTitle "Desktop icon"

${LangFileString} SecCoreDescription "The TD Tech files."
${LangFileString} SecFileAssocDescription "Files with a .FCStd extension will automatically open in TD Tech."
${LangFileString} SecDesktopDescription "A TD Tech icon on the desktop."

${LangFileString} AlreadyInstalled "TD Tech ${APP_SERIES_KEY2} is already installed!$\r$\n\
				Do you nevertheless want to install TD Tech over the existing version?"
${LangFileString} NewerInstalled "You are trying to install an older version of TD Tech than what you have installed.$\r$\n\
				  If you really want this, you must uninstall the existing TD Tech $OldVersionNumber before."

${LangFileString} FinishPageRun "Launch TD Tech"

${LangFileString} UnNotInRegistryLabel "Unable to find TD Tech in the registry.$\r$\n\
					Shortcuts on the desktop and in the Start Menu will not be removed."
${LangFileString} UnInstallRunning "You must close TD Tech first!"
${LangFileString} UnNotAdminLabel "You must have administrator privileges to uninstall TD Tech!"
${LangFileString} UnReallyRemoveLabel "Are you sure you want to completely remove TD Tech and all of its components?"
${LangFileString} UnFreeCADPreferencesTitle 'TD Tech$\'s user preferences'

${LangFileString} SecUnPreferencesDescription 'Deletes TD Tech$\'s configuration$\r$\n\
						(folder $\"$AppPre\username\$\r$\n\
						$AppSuff\$\r$\n\
						${APP_DIR_USERDATA}$\")$\r$\n\
						for you or for all users (if you are admin).'
${LangFileString} DialogUnPreferences 'You chose to delete the TD Tech user configuration.$\r$\n\
						This will also delete all installed TD Tech addons, and will affect the$\r$\n\
						preferences for all versions of TD Tech.$\r$\n\
						Are you sure you want to proceed?'
${LangFileString} SecUnProgramFilesDescription "Uninstall TD Tech and all of its components."

${LangFileString} DirNotEmptyWarning "This folder already contains files or folders:$\r$\n$INSTDIR$\r$\n$\r$\nChoose an empty folder to install TD Tech."
${LangFileString} UnsafeLegacyFolder "Removing the old copy of TD Tech could delete other files in this folder:$\r$\n$RegisteredDir$\r$\n$\r$\nRun Setup again and choose a new, empty folder. Then clean up the old folder by hand. Keep anything that isn't part of TD Tech, and don't run the old uninstaller."
${LangFileString} RegisteredUninstallFailed "Setup couldn't remove the old copy of TD Tech, so it didn't install the new one."
${LangFileString} InvalidInstallPath "TD Tech Setup couldn't open this folder:$\r$\n$INSTDIR"
