std::string Server::startBgSave() {
    if (childPid != -1) return "Background save or AOF rewrite already in progress";
    childDirtyAtFork = dirty;
    const pid_t pid = ::fork();
    if (pid < 0) return std::string("fork failed: ") + std::strerror(errno);
    if (pid == 0) {  // ---- child: sees a frozen copy of the dataset ----
        closeInheritedFds();
        int code = 0;
        try {
            writeSnapshotFile(db, snapshotPath());
        } catch (const std::exception& e) {
            std::fprintf(stderr, "background save failed: %s\n", e.what());
            code = 1;
        }
        ::_exit(code);  // _exit: skip destructors/atexit handlers that belong to the parent
    }
    childPid = pid;
    childKind = ChildKind::Snapshot;
    logf(LogLevel::Info, "background saving started (pid %d)", static_cast<int>(pid));
    return "";
}
