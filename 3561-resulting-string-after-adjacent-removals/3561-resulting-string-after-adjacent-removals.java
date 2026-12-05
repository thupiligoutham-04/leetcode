class Solution {
    public String resultingString(String s) {
        StringBuilder sb = new StringBuilder();
        int top = -1;
        for (char ch : s.toCharArray()) {
            if (sb.length() != 0) {
                int d = Math.abs(ch - sb.charAt(sb.length() - 1));
                if (d == 1 || d == 25) {
                    sb.deleteCharAt(top--);
                } else {
                    sb.append(ch);
                    top++;
                }
            } else {
                sb.append(ch);
                top++;
            }
        }
        return sb.toString();
    }
}