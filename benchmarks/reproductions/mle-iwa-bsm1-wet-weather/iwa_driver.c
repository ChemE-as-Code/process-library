#ifdef _WIN32
#define IWA_EXPORT __declspec(dllexport)
#else
#define IWA_EXPORT
#endif
/* Glue for the open-loop blocks and parameter settings in BSM1/openloop. */
enum { COMPONENTS = 13, BLOCK = 15, TANKS = 5, SETTLER = 80 };
enum { TSS = 13, FLOW = 14, KLA = 15, SETTLER_OFFSET = 65, DELAY_OFFSET = 145 };

static double par[] = {4, 10, .2, .5, .3, .5, 1, .4, .05, .8, .05, 3, .1, .8,
                       .67, .24, .08, .08, .06, .75, .75, .75, .75, .75};
static double volumes[] = {1000, 1000, 1333, 1333, 1333};
static double saturation = 8.0;
static const double aeration[] = {0, 0, 240, 240, 84};
static double settlers_par[] = {250, 474, .000576, .00286, .00228, 3000};
static double dimensions[] = {1500, 4};
static double layers[] = {5, 10};
static double clarifier_type = 0;
static double delay_days = .0001;
static const double internal = 55338, ras = 18446, waste = 385;

static void expose(double *state, double *delay_out, double *clarifier_in, double *clarifier_out)
{
    SimStruct delay_par = {{0, par, &delay_days}};
    SimStruct clarifier_par = {{0, settlers_par, dimensions, layers, &clarifier_type}};
    SimStruct last_par = {{0, par, &volumes[4], &saturation}};
    delay_mdlOutputs(delay_out, state + DELAY_OFFSET, 0, &delay_par, 0);
    asm_mdlOutputs(clarifier_in, state + 4 * COMPONENTS, delay_out, &last_par, 0);
    clarifier_in[FLOW] -= internal;
    clarifier_in[15] = ras;
    clarifier_in[16] = waste;
    settler_mdlOutputs(clarifier_out, state + SETTLER_OFFSET, clarifier_in, &clarifier_par, 0);
}

IWA_EXPORT
void iwa_derivatives(double *state, const double *feed, double *dst)
{
    double delayed[BLOCK], ci[17], co[113], mixed[BLOCK], tank_in[16];
    SimStruct delay_par = {{0, par, &delay_days}};
    SimStruct clarifier_par = {{0, settlers_par, dimensions, layers, &clarifier_type}};
    expose(state, delayed, ci, co);
    const double flow = feed[FLOW] + internal + ras;
    for (int j = 0; j <= TSS; ++j)
        mixed[j] = (feed[j] * feed[FLOW] + ci[j] * internal + co[j] * ras) / flow;
    mixed[FLOW] = flow;
    delay_mdlDerivatives(dst + DELAY_OFFSET, state + DELAY_OFFSET, mixed, &delay_par, 0);
    settler_mdlDerivatives(dst + SETTLER_OFFSET, state + SETTLER_OFFSET, ci, &clarifier_par, 0);
    for (int j = 0; j < BLOCK; ++j)
        tank_in[j] = delayed[j];
    for (int i = 0; i < TANKS; ++i) {
        SimStruct reactor_par = {{0, par, &volumes[i], &saturation}};
        tank_in[KLA] = aeration[i];
        asm_mdlDerivatives(dst + i * COMPONENTS, state + i * COMPONENTS, tank_in, &reactor_par, 0);
        asm_mdlOutputs(tank_in, state + i * COMPONENTS, delayed, &reactor_par, 0);
    }
}

IWA_EXPORT
void iwa_effluent(double *state, double *effluent)
{
    double delayed[BLOCK], ci[17], co[113];
    expose(state, delayed, ci, co);
    for (int j = 0; j < BLOCK; ++j)
        effluent[j] = co[16 + j];
}
