using Xunit;

namespace GildedRoseKata
{
    /// <summary>
    /// KT2: студенческие тесты Gilded Rose на xUnit (13 тестов).
    /// Ожидания по ПРАВИЛАМ ката, поэтому тесты на дефект D1
    /// (Conjured Mana Cake) падают: программа деградирует его как обычный товар.
    /// </summary>
    public class GildedRoseStudentTests
    {
        private static Item Update(params Item[] items)
        {
            var app = new GildedRose(items);
            app.UpdateQuality();
            return items[0];
        }

        [Fact]
        public void NormalBeforeDeadline()
        {
            var item = Update(new Item("Normal Item", 5, 20));
            Assert.Equal(4, item.SellIn);
            Assert.Equal(19, item.Quality);
        }

        [Fact]
        public void NormalAfterDeadline()
        {
            var item = Update(new Item("Normal Item", 0, 20));
            Assert.Equal(-1, item.SellIn);
            Assert.Equal(18, item.Quality);
        }

        [Fact]
        public void NormalQualityNotNegative()
        {
            var item = Update(new Item("Normal Item", 5, 0));
            Assert.Equal(4, item.SellIn);
            Assert.Equal(0, item.Quality);
        }

        [Fact]
        public void AgedBrieIncreases()
        {
            var item = Update(new Item("Aged Brie", 5, 20));
            Assert.Equal(4, item.SellIn);
            Assert.Equal(21, item.Quality);
        }

        [Fact]
        public void AgedBrieAfterDeadline()
        {
            var item = Update(new Item("Aged Brie", 0, 20));
            Assert.Equal(-1, item.SellIn);
            Assert.Equal(22, item.Quality);
        }

        [Fact]
        public void AgedBrieMax50()
        {
            var item = Update(new Item("Aged Brie", 5, 50));
            Assert.Equal(4, item.SellIn);
            Assert.Equal(50, item.Quality);
        }

        [Fact]
        public void SulfurasUnchanged()
        {
            var item = Update(new Item("Sulfuras, Hand of Ragnaros", 0, 80));
            Assert.Equal(0, item.SellIn);
            Assert.Equal(80, item.Quality);
        }

        [Fact]
        public void BackstageLong()
        {
            var item = Update(new Item("Backstage passes to a TAFKAL80ETC concert", 15, 20));
            Assert.Equal(14, item.SellIn);
            Assert.Equal(21, item.Quality);
        }

        [Fact]
        public void BackstageMedium()
        {
            var item = Update(new Item("Backstage passes to a TAFKAL80ETC concert", 10, 20));
            Assert.Equal(9, item.SellIn);
            Assert.Equal(22, item.Quality);
        }

        [Fact]
        public void BackstageShort()
        {
            var item = Update(new Item("Backstage passes to a TAFKAL80ETC concert", 5, 20));
            Assert.Equal(4, item.SellIn);
            Assert.Equal(23, item.Quality);
        }

        [Fact]
        public void BackstageAfterConcert()
        {
            var item = Update(new Item("Backstage passes to a TAFKAL80ETC concert", 0, 20));
            Assert.Equal(-1, item.SellIn);
            Assert.Equal(0, item.Quality);
        }

        [Fact]
        public void ConjuredBeforeDeadline()
        {
            var item = Update(new Item("Conjured Mana Cake", 3, 10));
            Assert.Equal(2, item.SellIn);
            Assert.Equal(8, item.Quality);
        }

        [Fact]
        public void ConjuredAfterDeadline()
        {
            var item = Update(new Item("Conjured Mana Cake", 0, 10));
            Assert.Equal(-1, item.SellIn);
            Assert.Equal(6, item.Quality);
        }
    }
}
