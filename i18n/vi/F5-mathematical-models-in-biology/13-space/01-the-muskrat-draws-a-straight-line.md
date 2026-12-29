---
title: Chuột xạ hương vẽ một đường thẳng
source: content/F5-mathematical-models-in-biology/13-space/01-the-muskrat-draws-a-straight-line.md
source_hash: "eb692eb4"
translator: agent:f5-ch13
reviewed_by: ""
---

Hãy lấy tấm bản đồ của @fig:f5-13-opening-plate và quên các thành phố đi. Mỗi năm có một đường khép kín, và bên trong đường ấy người ta đã thấy chuột xạ hương. Trên một tấm bản đồ như thế, bạn đo được gì?

Không phải số con vật. Không ai đếm chúng. Nhưng bạn đo được *diện tích*. Ulbrich in tấm bản đồ này trong một cuốn sách về chuột xạ hương năm 1930, và năm 2023 David Shanafelt vẽ lại nó thành dữ liệu mở, để máy tính có thể cộng các kilômét vuông [@shanafelt2023].

| Năm | 1909 | 1911 | 1915 | 1920 | 1927 |
| --- | --- | --- | --- | --- | --- |
| Diện tích, km² | 6 004 | 14 899 | 35 097 | 80 908 | 199 415 |

Diện tích có nhân đôi hết lần này đến lần khác như trong Tập F1 không? Từ 1909 đến 1911 nó tăng 2,5 lần, trong hai năm. Từ 1920 đến 1927 nó lại tăng 2,5 lần, nhưng lần này mất bảy năm. Vậy đây không phải là sự nhân đôi với một thời gian cố định.

## Từ diện tích đến khoảng cách

Năm 1951, John Skellam thử một cách nhìn khác [@skellam1951]. Hãy lấy *căn bậc hai* của diện tích. Để thấy điều đó nghĩa là gì, hãy thay mỗi đường bao lởm chởm bằng một hình tròn có cùng diện tích. Hình tròn ấy có bán kính $R$:

$$ R = \sqrt{\frac{\text{area}}{\pi}}. $$

Với năm 1909, ta được $\sqrt{6004/3.14} = 43.7$ kilômét.

| Năm | 1909 | 1911 | 1915 | 1920 | 1927 |
| --- | --- | --- | --- | --- | --- |
| Bán kính $R$, km | 43,7 | 68,9 | 105,7 | 160,5 | 251,9 |
| Số kilômét mỗi năm kể từ cột trước | | 12,6 | 9,2 | 11,0 | 13,1 |

Hàng cuối lên xuống đôi chút, nhưng nó không tăng dần.

@fig:f5-13-radius có đủ mọi năm. Các điểm nằm dọc theo một đường thẳng.

::: figure fig:f5-13-radius {fig=f5-13-radius width=1 alt="Bán kính tính bằng kilômét theo năm. Mười hai chấm đặc đi lên từ 4,5 km năm 1905 đến 251,9 km năm 1927, sát một đường thẳng có tên 11,3 km mỗi năm. Mười chấm rỗng, cho 1916 đến 1919 và 1921 đến 1926, nằm trên đường ấy hoặc thấp hơn nó đến 20 km."}
Bán kính của hình tròn có cùng diện tích với vùng sống, cho mỗi năm trên bản đồ. Chấm đặc: bản đồ có đủ toàn bộ ranh giới. Chấm rỗng: có thể thiếu một phần ranh giới phía tây. Đường thẳng được khớp với các chấm đặc. Diện tích tính từ dữ liệu của @shanafelt2023data.
:::

::: evidence ev:f5-13-muskrat-map (Vùng sống có lớn lên với nhịp đều không?)
*Câu hỏi.* Chuột xạ hương ngày càng đông. Rìa vùng đất của chúng có tiến ngày càng nhanh không?

*Phương pháp.* Trên bản đồ của mỗi năm từ 1905 đến 1927 (thiếu năm 1906), người ta đo diện tích bên trong đường bao rồi đổi thành bán kính. Tấm bản đồ năm 1930 được quét, đặt chồng lên một bản đồ hiện đại và vẽ lại [@shanafelt2023].

*Đối chứng.* Không có một châu Âu thứ hai không có chuột xạ hương. Thay cho đối chứng, phép tính được làm hai lần: một lần với mười hai năm có ranh giới đầy đủ, và một lần với cả 22 năm. Hai độ dốc là 11,3 và 10,8 kilômét mỗi năm.

*Kết quả.* Các điểm nằm dọc theo một đường thẳng. Không điểm nào trong mười hai điểm ấy cách nó quá 7 kilômét, và đường thẳng chạm số không vào năm 1905, năm chúng thoát ra.

*Loại trừ.* Một rìa tiến ngày càng nhanh, theo nhịp của số con vật. Khi ấy đường biểu diễn sẽ cong lên.

*Còn bỏ ngỏ.* Các đường bao phụ thuộc vào việc ai đã tìm ở đâu. Những cách đo khác cho những tốc độ khác.
:::

::: example ex:f5-13-a-year-not-used (Hỏi đường thẳng về một năm)
Đường thẳng nói gì về năm 1913? Nó bắt đầu ở 1905,2, nên năm 1913 là 7,8 năm sau đó:
$$ R = \qty{11.3}{km/yr} \times \qty{7.8}{yr} = \qty{88}{km}. $$
Bản đồ cho diện tích 25 030 kilômét vuông, tức bán kính 89,3 kilômét.
:::

## Điều cần được giải thích

Năm 1927 có nhiều chuột xạ hương hơn năm 1909 rất nhiều. Vì sao bấy nhiêu con vật thêm vào không đẩy rìa ra ngoài nhanh hơn?

Trong câu chuyện của ta, một con chuột xạ hương làm hai việc. Nó đi lang thang, và nó sinh con. Mỗi việc riêng lẻ không thể vẽ nên đường thẳng này. Vì thế ta xem từng việc khi việc kia bị tắt đi, rồi ghép chúng lại.

::: check chk:f5-13-factor-of-area
Một vùng sống mỗi năm rộng thêm cùng một số kilômét theo mọi hướng, và ở năm thứ 5 nó có diện tích 10 000 kilômét vuông. Lúc đầu nó là một điểm. Bạn chờ đợi diện tích nào ở năm thứ 10?
:::

::: check chk:f5-13-square-root
Hai người vẽ đồ thị cho cùng một bản đồ. Một người vẽ diện tích theo năm, người kia vẽ căn bậc hai của diện tích. Đồ thị nào cho thấy ngay nhịp có đều hay không, và đồ thị kia trông ra sao?
:::
