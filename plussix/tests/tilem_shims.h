void *tilem_try_malloc_atomic(size_t n) { return malloc(n); }
void *tilem_try_malloc0(size_t n) { return calloc(1, n); }
void *tilem_realloc(void *p, size_t n) { return realloc(p, n); }
void tilem_free(void *p) { free(p); }
void tilem_message(TilemCalc *c, const char *msg, ...) {}
void tilem_warning(TilemCalc *c, const char *msg, ...) { fprintf(stderr, "%s\n", msg); }
void tilem_internal(TilemCalc *c, const char *msg, ...) { fputs(msg, stderr); abort(); }
void *tilem_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc(size_t n) { return malloc(n); }
