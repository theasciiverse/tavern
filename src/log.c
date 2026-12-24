/*
 *
 * log.c for Tavern
 *
 * Copyright 2026 terra2o and contributors
 *
 * Licensed under GPLv3
 *
 */

#include "log.h"
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

/* 0 off, 1 info, 2 debug */
static int session_log_level(void)
{
    static int level = -1;

    if (level < 0) {
        const char *env = getenv("LOG_LEVEL");

        level = 0;
        if (env && strcmp(env, "info") == 0)
            level = 1;
        else if (env && (strcmp(env, "debug") == 0 || strcmp(env, "trace") == 0))
            level = 2;
    }
    return level;
}

static void session_log_stamp(const char *kind)
{
    char stamp[32];
    time_t now = time(NULL);

    strftime(stamp, sizeof(stamp), "%Y-%m-%dT%H:%M:%S", localtime(&now));
    fprintf(stderr, "%s %s ", stamp, kind);
}

void session_log(const char *kind, const char *text)
{
    if (session_log_level() < 1)
        return;
    session_log_stamp(kind);
    fprintf(stderr, "%s\n", text);
    fflush(stderr);
}

void session_log_key(int ch)
{
    if (session_log_level() < 2)
        return;
    session_log_stamp("key");
    fprintf(stderr, "%d%s%c\n", ch, ch > 32 && ch < 127 ? " " : "",
            ch > 32 && ch < 127 ? ch : ' ');
    fflush(stderr);
}

void log_message(MessageLog *log, const char *msg, LogSeverity s)
{
    int idx;

    session_log("message", msg);

    if (log->count < LOG_LINES) {
        idx = log->count++;
    } else {
        memmove(log->lines, log->lines + 1, sizeof(LogLine) * (LOG_LINES - 1));
        idx = LOG_LINES - 1;
    }

    strncpy(log->lines[idx].text, msg, LOG_LINE_LEN - 1);
    log->lines[idx].text[LOG_LINE_LEN - 1] = '\0';
    log->lines[idx].color_pair = s;
}
