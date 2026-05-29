import { StyleSheet } from 'react-native';

// ─── Design Tokens ────────────────────────────────────────────────────────────
export const colors = {
    // Brand
    primary: '#534AB7',
    orange: '#e67e22',
    orangeDark: '#b55c10',
    orangeLight: '#FFF3E0',
    orangeTint: 'rgba(230,126,34,0.14)',

    // Neutrals
    black: '#1a1a1a',
    white: '#ffffff',
    background: '#f0ede8',   // warm parchment — page bg
    surface: '#ffffff',   // card surface
    surfaceMuted: '#f8f6f2',   // subtle inset bg

    // Text
    text: '#1a1a1a',
    textSecondary: '#666666',
    textMuted: '#aaaaaa',
    textHint: '#cccccc',

    // Borders
    border: '#ede9e3',
    borderStrong: '#d9d4cc',

    // Semantic
    success: '#27ae60',
    successTint: 'rgba(39,174,96,0.14)',
    info: '#1976d2',
    infoTint: 'rgba(25,118,210,0.12)',

    // Star
    star: '#f4a926',

    // Shadow base
    shadow: '#000000',
};

export const radius = {
    sm: 8,
    md: 14,
    lg: 20,
    xl: 28,
    pill: 999,
};

export const spacing = {
    xs: 4,
    sm: 8,
    md: 12,
    lg: 16,
    xl: 20,
    xxl: 28,
};

// ─── Shared Styles ────────────────────────────────────────────────────────────
export const globalStyles = StyleSheet.create({

    // Layout
    container: {
        flex: 1,
        backgroundColor: colors.background,
    },
    containerCard: {
        flex: 1,
        backgroundColor: colors.background,
    },
    root: {
        flex: 1,
        backgroundColor: colors.background,
    },
    content: {
        paddingBottom: 48,
    },
    list: {
        paddingBottom: 32,
    },
    listCard: {
        paddingHorizontal: 14,
        paddingBottom: 40,
    },

    // ─── Header ───────────────────────────────────────────────
    headerWrapper: {
        backgroundColor: colors.background,
        paddingHorizontal: spacing.xl,
        paddingTop: 24,
        paddingBottom: spacing.md,
    },
    headerTopRow: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: spacing.lg,
    },
    greeting: {
        fontSize: 11,
        fontWeight: '400',
        letterSpacing: 1.5,
        textTransform: 'uppercase',
        color: colors.textMuted,
        marginBottom: 10,
        fontFamily: 'khw',
    },
    pageTitle: {
        fontSize: 28,
        fontWeight: '700',
        color: colors.text,
        lineHeight: 34,
        fontFamily: 'khw',
    },
    avatar: {
        width: 42,
        height: 42,
        borderRadius: radius.pill,
        backgroundColor: colors.orange,
        justifyContent: 'center',
        alignItems: 'center',
    },
    avatarText: {
        color: colors.white,
        fontSize: 15,
        fontWeight: '700',
        fontFamily: 'khw',
    },

    // ─── Search Bar ───────────────────────────────────────────
    searchBar: {
        flexDirection: 'row',
        alignItems: 'center',
        gap: spacing.sm,
        backgroundColor: colors.white,
        borderRadius: radius.md,
        paddingHorizontal: 14,
        paddingVertical: 12,
        marginBottom: spacing.lg,
        borderWidth: 0.5,
        borderColor: colors.border,
    },
    searchText: {
        fontSize: 14,
        color: colors.textHint,
        flex: 1,
        fontFamily: 'khw',
    },

    // ─── Category Chips ───────────────────────────────────────
    chipsRow: {
        flexDirection: 'row',
        gap: spacing.sm,
        marginBottom: spacing.xl,
    },
    chip: {
        paddingHorizontal: 14,
        paddingVertical: 7,
        borderRadius: radius.pill,
        borderWidth: 0.5,
        borderColor: colors.border,
        backgroundColor: colors.white,
    },
    chipActive: {
        backgroundColor: colors.black,
        borderColor: colors.black,
    },
    chipText: {
        fontSize: 12,
        fontWeight: '500',
        color: colors.textSecondary,
        fontFamily: 'khw',
    },
    chipTextActive: {
        color: colors.white,
    },

    // ─── Section Row ──────────────────────────────────────────
    sectionRow: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        paddingHorizontal: spacing.xl,
        marginBottom: spacing.md,
    },
    sectionLabel: {
        fontSize: 11,
        fontWeight: '600',
        letterSpacing: 2,
        textTransform: 'uppercase',
        color: colors.textMuted,
        fontFamily: 'khw',
    },
    seeAll: {
        fontSize: 12,
        fontWeight: '500',
        color: colors.orange,
        fontFamily: 'khw',
    },

    // ─── Grid Card ────────────────────────────────────────────
    card: {
        backgroundColor: colors.surface,
        flex: 1,
        margin: 6,
        borderRadius: radius.lg,
        overflow: 'hidden',
        borderWidth: 0.5,
        borderColor: colors.border,
        shadowColor: colors.shadow,
        shadowOffset: { width: 0, height: 2 },
        shadowOpacity: 0.04,
        shadowRadius: 8,
        elevation: 2,
    },
    imageWrapper: {
        position: 'relative',
        width: '100%',
        height: 130,
    },
    foodImageCard: {
        width: '100%',
        height: '100%',
    },
    imageFallback: {
        width: '100%',
        height: '100%',
        backgroundColor: colors.orangeLight,
        justifyContent: 'center',
        alignItems: 'center',
    },
    imageFallbackEmoji: {
        fontSize: 42,
    },
    foodImage: {
        width: '100%',
        height: 130,
        backgroundColor: colors.surfaceMuted,
    },

    // Badge (top-left on image)
    badgeTag: {
        position: 'absolute',
        top: 9,
        left: 9,
        borderRadius: radius.pill,
        paddingHorizontal: 8,
        paddingVertical: 3,
        zIndex: 1,
    },
    badgeTagDefault: {
        backgroundColor: 'rgba(255,255,255,0.92)',
    },
    badgeTagHot: {
        backgroundColor: colors.orangeTint,
    },
    badgeTagNew: {
        backgroundColor: colors.successTint,
    },
    badgeTagVeg: {
        backgroundColor: colors.infoTint,
    },
    badgeTagText: {
        fontSize: 10,
        fontWeight: '600',
        color: colors.textSecondary,
        fontFamily: 'khw',
    },
    badgeTagHotText: {
        color: colors.orangeDark,
    },
    badgeTagNewText: {
        color: '#1a7a42',
    },
    badgeTagVegText: {
        color: colors.info,
    },

    // Favorite button (top-right on image)
    favoriteBtnCard: {
        position: 'absolute',
        top: 9,
        right: 9,
        width: 28,
        height: 28,
        borderRadius: radius.pill,
        backgroundColor: 'rgba(255,255,255,0.92)',
        justifyContent: 'center',
        alignItems: 'center',
        zIndex: 1,
    },

    // Card body
    info: {
        padding: 11,
        paddingBottom: 13,
    },
    starsRow: {
        flexDirection: 'row',
        gap: 1,
        marginBottom: 5,
    },
    starFull: {
        fontSize: 10,
        color: colors.star,
    },
    starEmpty: {
        fontSize: 10,
        color: colors.border,
    },
    foodName: {
        fontSize: 14,
        fontWeight: '700',
        color: colors.text,
        lineHeight: 19,
        marginBottom: 3,
        fontFamily: 'khw',
    },
    foodDesc: {
        fontSize: 10,
        color: colors.textMuted,
        lineHeight: 14,
        marginBottom: 8,
        fontFamily: 'khw',
    },
    cardFooter: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
    },
    cardPrice: {
        fontSize: 15,
        fontWeight: '700',
        color: colors.orange,
        fontFamily: 'khw',
    },
    addBtn: {
        width: 28,
        height: 28,
        borderRadius: radius.pill,
        backgroundColor: colors.black,
        justifyContent: 'center',
        alignItems: 'center',
    },
    addBtnSuccess: {
        backgroundColor: colors.success,
    },

    // ─── Wide Card (horizontal / featured) ───────────────────
    wideCard: {
        backgroundColor: colors.surface,
        borderRadius: radius.lg,
        overflow: 'hidden',
        borderWidth: 0.5,
        borderColor: colors.border,
        flexDirection: 'row',
        marginHorizontal: 14,
        shadowColor: colors.shadow,
        shadowOffset: { width: 0, height: 2 },
        shadowOpacity: 0.04,
        shadowRadius: 8,
        elevation: 2,
    },
    wideImage: {
        width: 110,
        backgroundColor: colors.orangeLight,
        justifyContent: 'center',
        alignItems: 'center',
    },
    wideImageEmoji: {
        fontSize: 44,
    },
    wideBody: {
        flex: 1,
        padding: 14,
        paddingLeft: 12,
        justifyContent: 'space-between',
    },
    wideName: {
        fontSize: 18,
        fontWeight: '700',
        color: colors.text,
        marginBottom: 3,
        lineHeight: 22,
        fontFamily: 'khw',
    },
    wideMeta: {
        fontSize: 12,
        color: colors.textMuted,
        lineHeight: 17,
        marginBottom: 10,
        fontFamily: 'khw',
    },
    wideFooter: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
    },
    widePrice: {
        fontSize: 17,
        fontWeight: '700',
        color: colors.orange,
        fontFamily: 'khw',
    },
    wideBadge: {
        position: 'absolute',
        top: 10,
        right: 10,
        backgroundColor: colors.orange,
        borderRadius: radius.pill,
        paddingHorizontal: 9,
        paddingVertical: 3,
    },
    wideBadgeText: {
        color: colors.white,
        fontSize: 10,
        fontWeight: '600',
        fontFamily: 'khw',
    },
    orderPill: {
        backgroundColor: colors.black,
        borderRadius: radius.pill,
        paddingVertical: 8,
        paddingHorizontal: 16,
        flexDirection: 'row',
        alignItems: 'center',
        gap: 5,
    },
    orderPillText: {
        color: colors.white,
        fontSize: 12,
        fontWeight: '600',
        fontFamily: 'khw',
    },

    // ─── Detail Screen ────────────────────────────────────────
    heroWrapper: {
        position: 'relative',
        height: 280,
        backgroundColor: colors.white,
    },
    heroImage: {
        width: '100%',
        height: '100%',
    },
    heroFallback: {
        width: '100%',
        height: '100%',
        backgroundColor: colors.orangeLight,
        justifyContent: 'center',
        alignItems: 'center',
    },
    backBtn: {
        position: 'absolute',
        top: 48,
        left: 16,
        width: 38,
        height: 38,
        borderRadius: radius.pill,
        backgroundColor: 'rgba(255,255,255,0.90)',
        justifyContent: 'center',
        alignItems: 'center',
        shadowColor: colors.shadow,
        shadowOffset: { width: 0, height: 2 },
        shadowOpacity: 0.08,
        shadowRadius: 4,
        elevation: 4,
    },
    favoriteBtn: {
        position: 'absolute',
        top: 48,
        right: 16,
        width: 38,
        height: 38,
        borderRadius: radius.pill,
        backgroundColor: 'rgba(255,255,255,0.90)',
        justifyContent: 'center',
        alignItems: 'center',
        shadowColor: colors.shadow,
        shadowOffset: { width: 0, height: 2 },
        shadowOpacity: 0.08,
        shadowRadius: 4,
        elevation: 4,
    },
    body: {
        backgroundColor: colors.background,
        borderTopLeftRadius: radius.xl,
        borderTopRightRadius: radius.xl,
        marginTop: -24,
        padding: 24,
    },
    titleRow: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: 16,
    },
    name: {
        fontSize: 24,
        fontWeight: '700',
        color: colors.text,
        flex: 1,
        marginRight: 12,
        lineHeight: 30,
        fontFamily: 'khw',
    },
    priceBadge: {
        backgroundColor: colors.orange,
        borderRadius: radius.pill,
        paddingHorizontal: 14,
        paddingVertical: 7,
    },
    priceText: {
        color: colors.white,
        fontSize: 15,
        fontWeight: '700',
        fontFamily: 'khw',
    },
    divider: {
        height: 0.5,
        backgroundColor: colors.border,
        marginVertical: 16,
    },
    descLabel: {
        fontSize: 10,
        letterSpacing: 2.5,
        color: colors.textHint,
        fontWeight: '500',
        marginBottom: 8,
        textTransform: 'uppercase',
        fontFamily: 'khw',
    },
    desc: {
        fontSize: 15,
        lineHeight: 25,
        color: colors.textSecondary,
        marginBottom: 24,
        fontFamily: 'khw',
    },
    infoRow: {
        flexDirection: 'row',
        justifyContent: 'space-around',
        backgroundColor: colors.white,
        borderRadius: radius.lg,
        paddingVertical: 16,
        marginBottom: 28,
        borderWidth: 0.5,
        borderColor: colors.border,
    },
    infoItem: {
        alignItems: 'center',
        gap: 4,
    },
    infoText: {
        fontSize: 13,
        color: colors.textSecondary,
        fontWeight: '600',
        fontFamily: 'khw',
    },
    orderBtn: {
        backgroundColor: colors.black,
        borderRadius: radius.pill,
        paddingVertical: 16,
        flexDirection: 'row',
        justifyContent: 'center',
        alignItems: 'center',
        gap: 8,
    },
    orderText: {
        color: colors.white,
        fontSize: 16,
        fontWeight: '700',
        fontFamily: 'khw',
    },

    // ─── Typography ───────────────────────────────────────────
    mainTitle: {
        fontSize: 24,
        fontWeight: '700',
        color: colors.text,
        marginBottom: 10,
        fontFamily: 'khw',
    },
    subtitle: {
        fontSize: 11,
        fontWeight: '600',
        letterSpacing: 2,
        textTransform: 'uppercase',
        color: colors.textMuted,
        paddingHorizontal: 16,
        paddingTop: 20,
        paddingBottom: 8,
        fontFamily: 'khw',
    },
    subtitleCard: {
        fontSize: 11,
        fontWeight: '600',
        letterSpacing: 2,
        textTransform: 'uppercase',
        color: colors.textMuted,
        paddingHorizontal: 16,
        paddingTop: 20,
        paddingBottom: 8,
        fontFamily: 'khw',
    },

    // ─── Buttons ──────────────────────────────────────────────
    primaryBtn: {
        backgroundColor: colors.primary,
        padding: 15,
        borderRadius: radius.md,
        alignItems: 'center',
    },
    btnText: {
        color: colors.white,
        fontWeight: '700',
        fontSize: 16,
        fontFamily: 'khw',
    },

    // ─── Misc ─────────────────────────────────────────────────
    menu: {
        fontSize: 13,
        color: colors.textMuted,
        paddingHorizontal: 16,
        paddingTop: 12,
        paddingBottom: 4,
        fontFamily: 'khw',
    },
    menuCard: {
        fontSize: 13,
        color: colors.textMuted,
        paddingHorizontal: 16,
        paddingTop: 12,
        paddingBottom: 4,
        fontFamily: 'khw',
    },
    favBtnSmall: {
        width: 28,
        height: 28,
        borderRadius: radius.pill,
        backgroundColor: colors.surfaceMuted,
        justifyContent: 'center',
        alignItems: 'center',
    },
    priceBadgeCard: {
        position: 'absolute',
        bottom: 10,
        right: 10,
        backgroundColor: 'rgba(230,126,34,0.92)',
        borderRadius: radius.sm,
        paddingHorizontal: 10,
        paddingVertical: 4,
    },
    priceTextCard: {
        color: colors.white,
        fontSize: 12,
        fontWeight: '600',
        fontFamily: 'khw',
    },
    cardTop: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'flex-start',
        marginBottom: 5,
    },
    ratingRow: {
        flexDirection: 'row',
        alignItems: 'center',
        gap: 4,
        marginBottom: 8,
    },
    ratingText: {
        fontSize: 11,
        color: colors.textMuted,
        fontFamily: 'khw',
    },
});