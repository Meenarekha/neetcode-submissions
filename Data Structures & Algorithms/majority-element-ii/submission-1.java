class Solution {
    public List<Integer> majorityElement(int[] nums) {
        HashMap<Integer, Integer> freq = new HashMap<>();
        for(int num: nums){
            freq.put(num, freq.getOrDefault(num,0)+1);
        }
        List<Integer> res = new ArrayList<>();

        for(int num: freq.keySet()){
            if(freq.get(num)>nums.length/3){
                res.add(num);
            }
        }
    return res;
    }
}