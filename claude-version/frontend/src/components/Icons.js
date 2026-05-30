// SVG Icon components for the sidebar menu
import { h } from 'vue'

function Icon(svgPath, viewBox = '0 0 20 20') {
  return {
    render() {
      return h('svg', { viewBox, width: '1em', height: '1em', fill: 'currentColor' }, [
        h('path', { d: svgPath }),
      ])
    },
  }
}

export const DashboardFilled = Icon('M3 3h6v8H3V3zm0 10h6v4H3v-4zm8-10h6v4h-6V3zm0 6h6v8h-6V9z')
export const SalesFilled = Icon('M10 2a8 8 0 100 16 8 8 0 000-16zm-1 5h2v2H9V7zm0 3h2v4H9v-4z')
export const InventoryFilled = Icon('M3 2h14v3H3V2zm0 5h14v11H3V7zm3 2v2h8V9H6zm0 3v2h8v-2H6zm0 3v2h5v-2H6z')
export const MoneyFilled = Icon('M10 2a8 8 0 100 16 8 8 0 000-16zm3 5.5a2.5 2.5 0 01-2.5 2.5H9.5V11h3v2H9v1H7v-1H5.5v-2H7V8H5.5V6H7V5h2v1h1.5a.5.5 0 01.5.5v1z')
export const PeopleFilled = Icon('M10 10a4 4 0 100-8 4 4 0 000 8zm-7 5c0-2.5 3-4 7-4s7 1.5 7 4v1H3v-1z')
export const ToolFilled = Icon('M16.5 3.5a1 1 0 01.3.9l-.6 3.1a1 1 0 01-1.2.8l-3-.6a1 1 0 01-.7-1.2l.5-2.5a6 6 0 00-6.3 4.7 1 1 0 01-1.2.8l-2-.4a8 8 0 0113.5-6.9l.7.3zM4.5 16.5a1 1 0 01-.3-.9l.6-3.1a1 1 0 011.2-.8l3 .6a1 1 0 01.7 1.2l-.5 2.5A6 6 0 0015.5 11a1 1 0 011.2-.8l2 .4a8 8 0 01-13.5 6.9l-.7-.3z')
export const OtherFilled = Icon('M4 4h12v2H4V4zm0 4h12v2H4V8zm0 4h12v2H4v-2zm0 4h8v2H4v-2z')
export const AdminFilled = Icon('M10 2l8 4v4a8 8 0 01-8 8 8 8 0 01-8-8V6l8-4zm0 2.5L4.5 7.5v2.5a5.5 5.5 0 0010 0V7.5L10 4.5z')
export const StationFilled = Icon('M3 2h14v3H3V2zm0 5h14v11H3V7zm3 2v2h8V9H6zm0 3v2h8v-2H6zm0 3v2h5v-2H6z')
export const UserFilled = Icon('M10 10a4 4 0 100-8 4 4 0 000 8zm-7 5c0-2.5 3-4 7-4s7 1.5 7 4v1H3v-1z')
export const OverviewFilled = Icon('M3 3h6v8H3V3zm0 10h6v4H3v-4zm8-10h6v4h-6V3zm0 6h6v8h-6V9z')
export const LogoutFilled = Icon('M10 2a8 8 0 100 16 8 8 0 000-16zm2 5.5l3 2.5-3 2.5V9H5V7h7V5.5z')
export const LockFilled = Icon('M10 2a4 4 0 00-4 4v2H5a1 1 0 00-1 1v8a1 1 0 001 1h10a1 1 0 001-1V9a1 1 0 00-1-1h-1V6a4 4 0 00-4-4zm0 2a2 2 0 012 2v2H8V6a2 2 0 012-2zm0 7a1.5 1.5 0 011.5 1.5v1a1.5 1.5 0 01-3 0v-1A1.5 1.5 0 0110 11z')
export const Sun20Filled = Icon('M10 2a1 1 0 011 1v1a1 1 0 11-2 0V3a1 1 0 011-1zm0 12a4 4 0 100-8 4 4 0 000 8zM4.22 4.22a1 1 0 011.42 0l.7.7a1 1 0 01-1.42 1.42l-.7-.7a1 1 0 010-1.42zm11.14 0a1 1 0 010 1.42l-.7.7a1 1 0 11-1.42-1.42l.7-.7a1 1 0 011.42 0zM2 10a1 1 0 011-1h1a1 1 0 010 2H3a1 1 0 01-1-1zm13 0a1 1 0 011-1h1a1 1 0 010 2h-1a1 1 0 01-1-1zM4.93 14.07a1 1 0 011.41 0l.7.7a1 1 0 01-1.41 1.42l-.7-.7a1 1 0 010-1.42zm8.49 0a1 1 0 010 1.42l-.7.7a1 1 0 01-1.42-1.42l.7-.7a1 1 0 011.42 0zM10 17a1 1 0 011 1v1a1 1 0 01-2 0v-1a1 1 0 011-1z', '0 0 20 20')
export const WeatherMoon20Filled = Icon('M17.39 15.14A7.5 7.5 0 015.86 3.61a7.5 7.5 0 1011.53 11.53z', '0 0 20 20')
export const Person20Filled = Icon('M10 10a4 4 0 100-8 4 4 0 000 8zm-7 5c0-2.5 3-4 7-4s7 1.5 7 4v1H3v-1z', '0 0 20 20')
